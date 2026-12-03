"""Dusk Atlas render engine: evolving dusk->night lake scene with synthesized ambience.

Usage:
  python engine/render.py presets/demo_lake.json --out output/demo.mp4
  python engine/render.py presets/demo_lake.json --preview output/prev --scale 0.25   # PNG snapshots only, no ffmpeg

Everything is driven by the preset JSON. t in [0,1] is the scene's progression
(dusk at 0, deep night at 1); a 1-hour video and a 1-minute demo use the same scene,
only the duration differs.
"""
import argparse, json, math, subprocess, sys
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
class LakeScene:
    def __init__(self, p, W, H, seed):
        self.p, self.W, self.H = p, W, H
        rng = np.random.default_rng(seed)
        self.wl = int(H * p.get("water_line", 0.68))          # water line row
        wl = self.wl
        yy = np.arange(H, dtype=F)[:, None]
        xx = np.arange(W, dtype=F)[None, :]

        # hills (above water line) and foreground bank (below)
        far = ridge(W, wl - H * 0.015, H * 0.06, rng)
        near = ridge(W, wl + 1, H * 0.035, rng, 3)
        self.far_mask = (yy >= far[None, :]) & (yy < wl)
        self.near_mask = (yy >= near[None, :]) & (yy < wl)
        xs = np.arange(W, dtype=F) / W
        bank = H - H * 0.13 * np.clip(1 - xs / 0.42, 0, 1) ** 1.6 - H * 0.02 * np.sin(xs * 9 + 1)
        blades = rng.random(W) ** 3 * H * 0.012              # grass blades
        bank -= np.convolve(blades, np.ones(3) / 3, mode="same")
        self.bank_mask = yy >= bank[None, :]

        # stars
        n = int(p.get("stars", 1400) * (W * H) / (1920 * 1080))
        sy = (rng.random(n) ** 1.5 * (wl - H * 0.08)).astype(int)
        sx = rng.integers(0, W, n)
        self.stars = dict(x=sx, y=sy, thr=rng.uniform(0.12, 0.85, n).astype(F),
                          mag=(rng.random(n) ** 3 * 0.9 + 0.1).astype(F),
                          ph=rng.uniform(0, 6.28, n).astype(F), fq=rng.uniform(0.3, 1.6, n).astype(F))

        # moon sprite (additive)
        R = max(3, int(H * 0.028))
        G = R * 5
        gy, gx = np.mgrid[-G:G + 1, -G:G + 1].astype(F)
        d = np.sqrt(gx * gx + gy * gy)
        disk = np.clip(R + 0.5 - d, 0, 1)
        halo = np.exp(-(d / (R * 2.0)) ** 2) * 0.18
        self.moon = disk[..., None] * hexrgb("#d9ccb4") * 0.85 + halo[..., None] * hexrgb("#c9b48f")
        self.moonG = G

        # fireflies
        k = p.get("fireflies", 22)
        self.ff = dict(x0=rng.uniform(0.02, 0.45, k), y0=rng.uniform(0.86, 0.98, k),
                       ph=rng.uniform(0, 6.28, (k, 4)), thr=rng.uniform(0.45, 0.8, k))
        s = max(2, int(H * 0.006))
        fy, fx = np.mgrid[-s * 3:s * 3 + 1, -s * 3:s * 3 + 1].astype(F)
        self.ffsprite = np.exp(-(fx * fx + fy * fy) / (s * s * 0.8))[..., None] * hexrgb("#d8f070") * 0.9

        # water reflection index tables
        wr = np.arange(wl, H)
        self.src_rows = np.clip(2 * wl - wr - 1, 0, wl - 1)
        self.depth = ((wr - wl) / max(H - wl, 1)).astype(F)

        # vignette + dither
        v = ((xx / W - 0.5) ** 2 + (yy / H - 0.5) ** 2)
        self.vig = (1 - 0.55 * v).astype(F)[..., None]
        self.dither = [rng.normal(0, 0.8, (H, W, 1)).astype(F) for _ in range(4)]
        self.xs_norm = (np.arange(W, dtype=F) / W)

    def frame(self, t, sec, idx):
        p, W, H, wl = self.p, self.W, self.H, self.wl
        top = keyed(t, p["sky_top"])
        hor = keyed(t, p["sky_horizon"])
        img = np.empty((H, W, 3), F)

        # sky gradient + sunset glow
        s = (np.arange(wl, dtype=F) / wl) ** 0.85
        img[:wl] = (top[None, :] * (1 - s[:, None]) + hor[None, :] * s[:, None])[:, None, :]
        g = (1 - smooth(t / 0.45)) * 0.9
        if g > 0.002:
            vy = np.exp(-((wl - np.arange(wl, dtype=F)) / (H * 0.16)) ** 2)
            vx = np.exp(-((self.xs_norm - p.get("sun_x", 0.3)) / 0.35) ** 2)
            img[:wl] += (g * vy[:, None, None] * vx[None, :, None]) * hexrgb(p.get("glow", "#ff9a5a"))

        # stars
        st = self.stars
        vis = np.clip((t - st["thr"]) / 0.12, 0, 1) * st["mag"]
        tw = 0.75 + 0.25 * np.sin(sec * st["fq"] + st["ph"])
        b = (vis * tw * 255)[:, None] * np.array([0.92, 0.95, 1.0], F)
        img[st["y"], st["x"]] += b

        # moon rising on an arc (right side)
        mt = smooth((t - 0.25) / 0.75)
        if mt > 0:
            mx = int(W * (0.86 - 0.18 * mt))
            my = int(wl - (wl * 0.62) * math.sin(mt * math.pi / 2) + H * 0.02)
            self._add_sprite(img, self.moon * min(1.0, mt * 3), mx, my)

        # hills
        dark = hexrgb("#05060c")
        img[self.far_mask] = hor * 0.35 + dark * 0.65
        img[self.near_mask] = hor * 0.18 + dark * 0.82

        # water: rippled reflection of everything above
        amp = W * 0.004
        shift = (amp * (0.3 + self.depth) * np.sin(self.depth * 140 + sec * 1.3)).astype(int)
        cols = (np.arange(W)[None, :] + shift[:, None]) % W
        refl = img[self.src_rows[:, None], cols]
        fade = (0.55 - 0.25 * self.depth)[:, None, None]
        img[wl:] = refl * fade + hexrgb("#04070e") * (1 - fade)

        # foreground bank
        img[self.bank_mask] = hexrgb("#020305")

        # fireflies
        ff = self.ff
        for i in range(len(ff["x0"])):
            a = smooth((t - ff["thr"][i]) / 0.15)
            if a <= 0:
                continue
            ph = ff["ph"][i]
            x = (ff["x0"][i] + 0.03 * math.sin(sec * 0.21 + ph[0]) + 0.015 * math.sin(sec * 0.53 + ph[1])) * W
            y = (ff["y0"][i] + 0.02 * math.sin(sec * 0.17 + ph[2])) * H
            pulse = max(0.0, math.sin(sec * 0.9 + ph[3])) ** 3
            self._add_sprite(img, self.ffsprite * (a * pulse), int(x), int(y))

        img *= self.vig
        img += self.dither[idx % 4]
        return np.clip(img, 0, 255).astype(np.uint8)

    def _add_sprite(self, img, spr, cx, cy):
        h, w = spr.shape[:2]
        x0, y0 = cx - w // 2, cy - h // 2
        ax0, ay0 = max(x0, 0), max(y0, 0)
        ax1, ay1 = min(x0 + w, self.W), min(y0 + h, self.H)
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
        for t in (0.0, 0.3, 0.6, 1.0):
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
    for i in range(total):
        ff.stdin.write(scene.frame(i / max(total - 1, 1), i / fps, i).tobytes())
        if i % (fps * 10) == 0:
            print(f"frame {i}/{total}", flush=True)
    ff.stdin.close()
    sys.exit(ff.wait())


if __name__ == "__main__":
    main()
