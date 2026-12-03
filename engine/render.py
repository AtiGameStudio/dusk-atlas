"""Dusk Atlas render engine: evolving dusk->night lake scene with synthesized ambience.

Usage:
  python engine/render.py presets/demo_lake.json --out output/demo.mp4
  python engine/render.py presets/demo_lake.json --preview output/prev --scale 0.25   # PNG snapshots only, no ffmpeg

Everything is driven by the preset JSON. t in [0,1] is the scene's progression
(dusk at 0, deep night at 1); a 1-hour video and a 1-minute demo use the same scene,
only the duration differs.
"""
import argparse, json, math, os, subprocess, sys
from pathlib import Path
import numpy as np

F = np.float32


# ---------------------------------------------------------------- helpers
def hexrgb(h):
    h = h.lstrip("#")
    return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], F)


def smooth(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


def keyed(t, keys):
    """keys: [[t, "#hex"], ...] sorted -> interpolated rgb"""
    if t <= keys[0][0]:
        return hexrgb(keys[0][1])
    for (t0, c0), (t1, c1) in zip(keys, keys[1:]):
        if t <= t1:
            a = smooth((t - t0) / max(t1 - t0, 1e-6))
            return hexrgb(c0) * (1 - a) + hexrgb(c1) * a
    return hexrgb(keys[-1][1])


def ridge(W, base, amp, rng, octaves=4):
    x = np.arange(W, dtype=F) / W
    y = np.zeros(W, F)
    for o in range(octaves):
        f = 2.0 * (2.1 ** o)
        y += (0.55 ** o) * np.sin(x * f * math.pi + rng.uniform(0, 6.28))
    y /= np.abs(y).max()
    return base - amp * y


# ---------------------------------------------------------------- scene
def _resize(a, h, w):
    """periodic cubic upscale of a small grid to exactly (h, w)"""
    from scipy.ndimage import zoom
    z = zoom(a, (h / a.shape[0], w / a.shape[1]), order=3, mode="grid-wrap", grid_mode=True)
    z = z[:h, :w]
    if z.shape != (h, w):
        z = np.pad(z, ((0, h - z.shape[0]), (0, w - z.shape[1])), mode="edge")
    return z.astype(F)


def fbm(h, w, cells, octaves, rng, gain=0.5):
    out = np.zeros((h, w), F)
    amp, tot = 1.0, 0.0
    for o in range(octaves):
        ch, cw = max(2, int(cells[0] * 2 ** o)), max(2, int(cells[1] * 2 ** o))
        out += amp * _resize(rng.random((ch, cw)), h, w)
        tot += amp
        amp *= gain
    return out / tot


def sstep(a, b, x):
    x = np.clip((x - a) / (b - a), 0, 1)
    return x * x * (3 - 2 * x)


def mountain_ridge(W, base, amp, rng, octaves=6, sharp=True):
    x = np.arange(W, dtype=F) / W
    y = np.zeros(W, F)
    for o in range(octaves):
        f = rng.uniform(0.55, 0.9) * (2.07 ** o) * rng.uniform(0.85, 1.15)
        s = np.sin(x * f * math.pi * 2 + rng.uniform(0, 6.28)) * rng.uniform(0.7, 1.0)             + 0.4 * np.sin(x * f * 3.31 * math.pi + rng.uniform(0, 6.28))
        s /= 1.4
        y += (0.5 ** o) * ((1 - np.abs(s)) * 2 - 1 if sharp and o < 3 else s)
    y = (y - y.min()) / (y.max() - y.min())
    return base - amp * y


class LakeScene:
    """Layered mountains, drifting clouds, mist, lit cabin, moon glitter on water."""

    def __init__(self, p, W, H, seed):
        self.p, self.W, self.H = p, W, H
        rng = np.random.default_rng(seed)
        self.wl = wl = int(H * p.get("water_line", 0.66))
        yy = np.arange(H, dtype=F)[:, None]
        xs = np.arange(W, dtype=F)

        # mountain layers: far -> near (aerial perspective)
        specs = [(wl - H * 0.10, H * 0.22, 7, True), (wl - H * 0.05, H * 0.15, 6, True),
                 (wl - H * 0.015, H * 0.07, 5, False)]
        self.layers = []
        for i, (base, amp, octv, sharp) in enumerate(specs):
            r = mountain_ridge(W, base, amp, rng, octv, sharp)
            self.layers.append(r)
        # near shore: low hills with pine trees and the cabin
        near = mountain_ridge(W, wl + 1, H * 0.025, rng, 4, False)
        cab_x = int(W * p.get("cabin_x", 0.22))
        trees = np.zeros(W, F)
        for _ in range(int(W / 14)):
            x0 = rng.uniform(0, W)
            if abs(x0 - cab_x) < W * 0.035:
                continue
            h = rng.uniform(0.02, 0.06) * H
            prof = h - np.abs(xs - x0) * (h / (h * 0.22 + 1))
            trees = np.maximum(trees, prof)
        near_r = near - trees
        # cabin
        cw, ch = int(W * 0.03), int(H * 0.022)
        cy = int(near[cab_x])
        body_top = cy - ch
        roof = np.clip(ch * 0.9 - np.abs(xs - cab_x) * (ch * 0.9) / (cw * 0.62), 0, None)
        in_body = np.abs(xs - cab_x) <= cw / 2
        near_r = np.where(in_body, np.minimum(near_r, body_top), near_r)
        near_r = np.minimum(near_r, np.where(roof > 0, body_top - roof, near_r))
        self.layers.append(near_r)
        self.masks = [(yy >= r[None, :]) & (yy < wl) for r in self.layers]
        wx0, wy0 = cab_x - cw // 5, body_top + ch // 4
        self.window = (slice(wy0, wy0 + max(2, ch // 3)), slice(wx0, wx0 + max(2, cw // 4)))
        self.win_c = (wx0 + cw // 8, wy0 + ch // 6)
        g = int(H * 0.05)
        gy, gx = np.mgrid[-g:g + 1, -g:g + 1].astype(F)
        self.win_glow = np.exp(-(gx * gx + gy * gy) / (g * g * 0.08))[..., None] * hexrgb("#ffb35c")

        # foreground bank (below water) with grass
        bank = H - H * 0.12 * np.clip(1 - xs / W / 0.45, 0, 1) ** 1.5
        blades = rng.random(W) ** 4 * H * 0.018
        bank -= np.convolve(blades, np.ones(3) / 3, mode="same")
        self.bank_mask = yy >= bank[None, :]

        # clouds: tileable texture 2W wide, sky band only
        self.cb0, self.cb1 = int(H * 0.04), int(wl - H * 0.06)
        cbh = self.cb1 - self.cb0
        c = fbm(cbh, 2 * W, (3, 8), 5, rng)
        band = np.clip(np.sin(np.linspace(0, math.pi, cbh, dtype=F)), 0, 1)[:, None] ** 0.7
        self.cloud = (sstep(0.50, 0.72, c * band + 0.18 * band) * p.get("clouds", 0.85)).astype(F)
        self.cloud_shade = fbm(cbh, 2 * W, (6, 16), 3, rng)

        # mist: tileable low band over water line
        self.mb0, self.mb1 = int(wl - H * 0.08), int(wl + H * 0.06)
        mh = self.mb1 - self.mb0
        m = fbm(mh, 2 * W, (2, 10), 4, rng)
        prof = np.exp(-((np.arange(mh, dtype=F) - mh * 0.55) / (mh * 0.3)) ** 2)[:, None]
        self.mist = (sstep(0.35, 0.75, m) * prof * p.get("mist", 0.45)).astype(F)

        # milky way: faint diagonal band
        yy2, xx2 = np.mgrid[0:wl, 0:W].astype(F)
        d = (yy2 / wl - (0.9 - 0.8 * xx2 / W))
        mw = np.exp(-(d / 0.16) ** 2) * fbm(wl, W, (4, 8), 5, rng) ** 2
        self.milky = (mw[..., None] * hexrgb("#9aa4d8") * 0.55).astype(F)

        # stars
        n = int(p.get("stars", 1600) * (W * H) / (1920 * 1080))
        self.stars = dict(x=rng.integers(0, W, n), y=(rng.random(n) ** 1.4 * (wl - H * 0.12)).astype(int),
                          thr=rng.uniform(0.15, 0.7, n).astype(F), mag=(rng.random(n) ** 3 * 0.9 + 0.1).astype(F),
                          ph=rng.uniform(0, 6.28, n).astype(F), fq=rng.uniform(0.3, 1.6, n).astype(F),
                          col=rng.choice([[1, .93, .85], [.9, .95, 1], [1, 1, 1]], n).astype(F))

        # moon + sun sprites
        R = max(3, int(H * 0.024))
        G = R * 6
        gy, gx = np.mgrid[-G:G + 1, -G:G + 1].astype(F)
        d = np.sqrt(gx * gx + gy * gy)
        disk = np.clip(R + 0.5 - d, 0, 1)
        crater = 0.9 + 0.1 * _resize(rng.random((6, 6)), 2 * G + 1, 2 * G + 1)
        self.moon = (disk * crater)[..., None] * hexrgb("#e2d6bf") * 0.9 + \
            (np.exp(-(d / (R * 3)) ** 2) * 0.22)[..., None] * hexrgb("#aab4d0")
        Rs = int(R * 1.5)
        self.sun = np.clip(Rs + 0.5 - d, 0, 1)[..., None] * hexrgb("#ffd29a") + \
            (np.exp(-(d / (Rs * 2.5)) ** 2) * 0.5)[..., None] * hexrgb("#ff9a5a")

        # fireflies
        k = p.get("fireflies", 22)
        self.ff = dict(x0=rng.uniform(0.02, 0.42, k), y0=rng.uniform(0.88, 0.985, k),
                       ph=rng.uniform(0, 6.28, (k, 4)), thr=rng.uniform(0.4, 0.75, k))
        s = max(2, int(H * 0.005))
        fy, fx = np.mgrid[-s * 3:s * 3 + 1, -s * 3:s * 3 + 1].astype(F)
        self.ffsprite = np.exp(-(fx * fx + fy * fy) / (s * s * 0.8))[..., None] * hexrgb("#d8f070") * 0.9

        # water
        wr = np.arange(wl, H)
        self.src_rows = np.clip(2 * wl - wr - 1, 0, wl - 1)
        self.depth = ((wr - wl) / max(H - wl, 1)).astype(F)
        self.sparkle = [(rng.random((H - wl, W)) > 0.985).astype(F) for _ in range(6)]

        # post
        xx = xs[None, :]
        v = (xx / W - 0.5) ** 2 + (yy / H - 0.5) ** 2 * 1.3
        self.vig = (1 - 0.6 * v).astype(F)[..., None]
        self.grain = [rng.normal(0, 2.2, (H, W, 1)).astype(F) for _ in range(6)]
        self.xs_norm = xs / W

    # -------------------------------------------------------------
    def frame(self, t, sec, idx):
        from scipy.ndimage import gaussian_filter
        p, W, H, wl = self.p, self.W, self.H, self.wl
        top, hor = keyed(t, p["sky_top"]), keyed(t, p["sky_horizon"])
        night = smooth((t - 0.3) / 0.4)
        img = np.empty((H, W, 3), F)

        # sky + sunset glow
        s = (np.arange(wl, dtype=F) / wl) ** 0.85
        img[:wl] = (top[None, :] * (1 - s[:, None]) + hor[None, :] * s[:, None])[:, None, :]
        g = (1 - smooth(t / 0.4)) * 0.9
        sx = p.get("sun_x", 0.3)
        if g > 0.002:
            vy = np.exp(-((wl - np.arange(wl, dtype=F)) / (H * 0.18)) ** 2)
            vx = np.exp(-((self.xs_norm - sx) / 0.32) ** 2)
            img[:wl] += (g * vy[:, None, None] * vx[None, :, None]) * hexrgb(p.get("glow", "#ff9a5a"))

        # milky way + stars
        if night > 0:
            img[:wl] += self.milky * night
        st = self.stars
        vis = np.clip((t - st["thr"]) / 0.12, 0, 1) * st["mag"]
        tw = 0.7 + 0.3 * np.sin(sec * st["fq"] + st["ph"])
        img[st["y"], st["x"]] += (vis * tw * 255)[:, None] * st["col"]

        # sun sinking, moon rising
        su = smooth(t / 0.22)
        if su < 1:
            self._add(img[:wl], self.sun * (1 - su * 0.6), int(W * sx), int(wl - H * 0.1 + H * 0.16 * su))
        mt = smooth((t - 0.22) / 0.78)
        mx, my = int(W * (0.84 - 0.16 * mt)), int(wl - wl * 0.6 * math.sin(mt * math.pi / 2) + H * 0.03)
        if mt > 0:
            self._add(img[:wl], self.moon * min(1.0, mt * 3), mx, my)

        # clouds (lit by sunset, then by moon)
        off = int(sec * W * 0.0035) % (2 * W)
        cols = (np.arange(W) + off) % (2 * W)
        a = self.cloud[:, cols][..., None]
        sh = self.cloud_shade[:, cols][..., None]
        lit = hexrgb("#ffb08a") * (1 - night) + hexrgb("#7d86a8") * night
        dark = top * 0.6 + hor * 0.25
        yb = np.linspace(0, 1, self.cb1 - self.cb0, dtype=F)[:, None, None]
        ccol = dark + (lit - dark) * np.clip(yb * 0.9 + (sh - 0.5) * 0.8, 0, 1) * (0.55 + 0.45 * (1 - night))
        if mt > 0:
            yy = np.arange(self.cb0, self.cb1, dtype=F)[:, None, None]
            xx = np.arange(W, dtype=F)[None, :, None]
            md = np.exp(-(((xx - mx) ** 2 + (yy - my) ** 2) / (H * 0.18) ** 2))
            ccol = ccol + md * hexrgb("#c8cbe0") * 0.7 * mt
        band = img[self.cb0:self.cb1]
        img[self.cb0:self.cb1] = band * (1 - a) + ccol * a

        # mountains (aerial perspective) + cabin
        dk = hexrgb("#05060c")
        n = len(self.masks)
        for i, m in enumerate(self.masks):
            k = i / (n - 1)
            haze = 0.62 * (1 - k) ** 1.3
            img[m] = hor * haze + dk * (1 - haze) + (top * 0.15 * (1 - k))
        win = smooth((t - 0.25) / 0.08) * (0.85 + 0.15 * math.sin(sec * 1.7) * math.sin(sec * 0.63))
        if win > 0:
            img[self.window] = hexrgb("#ffc67a") * win
            self._add(img, self.win_glow * win * 0.6, *self.win_c)

        # water: rippled reflection, moon glitter
        amp = W * 0.0022
        shift = np.round(amp * (0.2 + self.depth) * (np.sin(self.depth * 90 + sec * 1.1) + 0.5 * np.sin(self.depth * 37 - sec * 0.7))).astype(int)
        cols = (np.arange(W)[None, :] + shift[:, None]) % W
        refl = img[self.src_rows[:, None], cols]
        fade = (0.6 - 0.25 * self.depth)[:, None, None]
        img[wl:] = refl * fade + hexrgb("#04070e") * (1 - fade)
        if mt > 0:
            path = np.exp(-((np.arange(W, dtype=F) - mx) / (W * 0.03 * (0.4 + self.depth[:, None]))) ** 2)
            sp = self.sparkle[(idx // 5) % 6] * path
            img[wl:] += sp[..., None] * hexrgb("#d9d4c4") * 0.8 * mt

        # mist over the water line
        moff = int(sec * W * 0.0015) % (2 * W)
        mcols = (np.arange(W) + moff) % (2 * W)
        ma = self.mist[:, mcols][..., None]
        mcol = hor * 0.55 + hexrgb("#8890aa") * 0.25 * night + hexrgb("#ffb08a") * 0.2 * (1 - night)
        img[self.mb0:self.mb1] = img[self.mb0:self.mb1] * (1 - ma) + mcol * ma

        # foreground bank + fireflies
        img[self.bank_mask] = hexrgb("#020305")
        ff = self.ff
        for i in range(len(ff["x0"])):
            fa = smooth((t - ff["thr"][i]) / 0.15)
            if fa <= 0:
                continue
            ph = ff["ph"][i]
            x = (ff["x0"][i] + 0.03 * math.sin(sec * 0.21 + ph[0]) + 0.015 * math.sin(sec * 0.53 + ph[1])) * W
            y = (ff["y0"][i] + 0.02 * math.sin(sec * 0.17 + ph[2])) * H
            pulse = max(0.0, math.sin(sec * 0.9 + ph[3])) ** 3
            self._add(img, self.ffsprite * (fa * pulse), int(x), int(y))

        # bloom: blur of bright parts at 1/8 res
        from PIL import Image
        small = img[::8, ::8]
        br = gaussian_filter(np.clip(small - 150, 0, None), (3, 3, 0))
        br = np.clip(br * 0.9, 0, 255).astype(np.uint8)
        img += np.asarray(Image.fromarray(br).resize((W, H), Image.BILINEAR), dtype=F)

        img *= self.vig
        img += self.grain[idx % 6]
        return np.clip(img, 0, 255).astype(np.uint8)

    def _add(self, img, spr, cx, cy):
        h, w = spr.shape[:2]
        H, W = img.shape[:2]
        x0, y0 = cx - w // 2, cy - h // 2
        ax0, ay0, ax1, ay1 = max(x0, 0), max(y0, 0), min(x0 + w, W), min(y0 + h, H)
        if ax0 >= ax1 or ay0 >= ay1:
            return
        img[ay0:ay1, ax0:ax1] += spr[ay0 - y0:ay1 - y0, ax0 - x0:ax1 - x0]


# ---------------------------------------------------------------- audio
def synth_audio(p, dur, sr=48000, seed=1):
    from scipy.signal import butter, sosfilt
    rng = np.random.default_rng(seed)
    n = int(dur * sr)
    tt = np.arange(n) / sr
    prog = tt / dur                                          # scene progression 0..1

    def lp(x, f):
        return sosfilt(butter(2, f, "low", fs=sr, output="sos"), x)

    def bp(x, lo, hi):
        return sosfilt(butter(2, [lo, hi], "band", fs=sr, output="sos"), x)

    def slow(k=0.05, ph=0.0):
        return 0.5 + 0.5 * np.sin(2 * np.pi * k * tt + ph)

    L = np.zeros(n)
    R = np.zeros(n)

    # 1) brown-ish noise bed (water/air)
    for ch in (L, R):
        w = rng.normal(0, 1, n)
        b = lp(np.cumsum(w) * 0.02 - lp(np.cumsum(w) * 0.02, 0.5), 400)
        ch += b / (np.abs(b).max() + 1e-9) * 0.22

    # 2) wind: band noise, slow gusts, drifting left<->right (spatial)
    wind = bp(rng.normal(0, 1, n), 250, 1200)
    wind /= np.abs(wind).max() + 1e-9
    gust = 0.35 + 0.65 * slow(0.031) * slow(0.073, 1.3)
    pan = 0.5 + 0.4 * np.sin(2 * np.pi * 0.011 * tt)
    wamp = 0.12 * (1 - 0.5 * prog)                           # wind calms toward night
    L += wind * gust * wamp * np.sqrt(1 - pan)
    R += wind * gust * wamp * np.sqrt(pan)

    # 3) water lapping on the shore (left, near)
    lap = lp(rng.normal(0, 1, n), 700)
    lap /= np.abs(lap).max() + 1e-9
    env = np.clip(np.sin(2 * np.pi * 0.19 * tt + np.sin(2 * np.pi * 0.05 * tt) * 2), 0, 1) ** 4
    L += lap * env * 0.10
    R += lap * env * 0.05

    # 4) crickets fade in with the night, two groups far left / far right
    if p.get("crickets", True):
        cf = np.clip((prog - 0.35) / 0.3, 0, 1) ** 2 * 0.035
        for gain_l, gain_r, f0, rate, ph in ((1.0, 0.25, 4300, 2.6, 0), (0.25, 1.0, 4700, 3.1, 1.7)):
            chirp = np.sin(2 * np.pi * f0 * tt)
            trill = (np.sin(2 * np.pi * 28 * tt) > 0.2).astype(float)
            burst = np.clip(np.sin(2 * np.pi * rate * tt + ph), 0, 1) ** 6
            c = chirp * trill * burst * cf * (0.6 + 0.4 * slow(0.07, ph))
            c = lp(c, 6000)
            L += c * gain_l
            R += c * gain_r

    # 5) warm drone pad, chord shifts from warm (dusk) to deep (night)
    pad = np.zeros(n)
    for f_dusk, f_night, g in ((110, 98, 0.5), (164.8, 146.8, 0.35), (220, 196, 0.25), (329.6, 293.7, 0.12)):
        f = f_dusk * (1 - prog) + f_night * prog
        phase = 2 * np.pi * np.cumsum(f) / sr
        pad += g * np.sin(phase) * (0.7 + 0.3 * slow(0.04, f))
    pad = lp(pad, 900) * 0.06 * p.get("pad", 1.0)
    L += pad
    R += pad

    # fade in/out, normalize
    fade = np.minimum(1, np.minimum(tt / 4, (dur - tt) / 4))
    st = np.stack([L * fade, R * fade], 1)
    st /= np.abs(st).max() + 1e-9
    return (st * 0.45 * 32767).astype(np.int16), sr


# ---------------------------------------------------------------- main
_JOB = None


def _render_one(i):
    scene, p, fps, total = _JOB
    u = i / max(total - 1, 1)
    tcur = 1 - (1 - u) ** p.get("ease", 1.0)
    return scene.frame(tcur, i / fps, i).tobytes()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("preset")
    ap.add_argument("--out", default=None)
    ap.add_argument("--preview", default=None, help="folder for PNG snapshots (no ffmpeg)")
    ap.add_argument("--scale", type=float, default=1.0)
    a = ap.parse_args()

    p = json.loads(Path(a.preset).read_text(encoding="utf-8"))
    W = int(p.get("width", 1920) * a.scale) // 2 * 2
    H = int(p.get("height", 1080) * a.scale) // 2 * 2
    fps, dur = p.get("fps", 30), float(p.get("duration", 60))
    scene = LakeScene(p, W, H, p.get("seed", 7))

    if a.preview:
        from PIL import Image
        out = Path(a.preview)
        out.mkdir(parents=True, exist_ok=True)
        for t in (0.0, 0.15, 0.3, 0.5, 0.75, 1.0):
            Image.fromarray(scene.frame(t, t * dur, 0)).save(out / f"t{int(t * 100):03d}.png")
        print("preview ok", out)
        return

    from scipy.io import wavfile
    out = Path(a.out or f"output/{Path(a.preset).stem}.mp4")
    out.parent.mkdir(parents=True, exist_ok=True)
    wav = out.with_suffix(".wav")
    audio, sr = synth_audio(p, dur, seed=p.get("seed", 7))
    wavfile.write(wav, sr, audio)
    print("audio ok", flush=True)

    cmd = ["ffmpeg", "-y", "-loglevel", "error",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(fps), "-i", "-",
           "-i", str(wav), "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(out)]
    ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    total = int(dur * fps)
    global _JOB
    _JOB = (scene, p, fps, total)
    import multiprocessing as mp
    procs = max(1, (os.cpu_count() or 1))
    if procs > 1 and hasattr(os, "fork"):
        with mp.get_context("fork").Pool(procs) as pool:
            for i, buf in enumerate(pool.imap(_render_one, range(total), chunksize=4)):
                ff.stdin.write(buf)
                if i % (fps * 10) == 0:
                    print(f"frame {i}/{total}", flush=True)
    else:
        for i in range(total):
            ff.stdin.write(_render_one(i))
            if i % (fps * 10) == 0:
                print(f"frame {i}/{total}", flush=True)
    ff.stdin.close()
    sys.exit(ff.wait())


if __name__ == "__main__":
    main()
