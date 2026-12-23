"""Nur Gecesi fon müziği: ney benzeri üflemeli + makam dem (drone) + yankı. Telifsiz, tamamen sentez.
python nurgecesi/muzik.py <cikti.wav> --sure 40 --makam hicaz|ussak|rast|nihavend --tohum 3 [--seviye -20]
Modül olarak: uret(sure, makam, tohum) -> float32 (N,2) 48 kHz, tepe ~0.5
"""
import argparse, numpy as np

SR = 48000
# makam dizileri (koma yerine 12-ton yaklaşımı; yarım ses = 1), karar (durak) 0
MAKAM = {
    'hicaz': [0, 1, 4, 5, 7, 8, 10, 12],
    'ussak': [0, 1.5, 3, 5, 7, 8, 10, 12],   # segah koması ~1.5
    'rast': [0, 2, 3.5, 5, 7, 9, 10.5, 12],
    'nihavend': [0, 2, 3, 5, 7, 8, 11, 12],
}


def ney_nota(f, sure, rng, siddet=1.0):
    n = int(sure * SR); t = np.arange(n) / SR
    # yavaş vibrato + hafif perde kayması (nefes)
    vib = 1 + 0.004 * np.sin(2 * np.pi * (4.6 + rng.uniform(-.4, .4)) * t) * np.clip(t / 1.2, 0, 1)
    faz = 2 * np.pi * np.cumsum(f * vib) / SR
    x = np.sin(faz) + .34 * np.sin(2 * faz + .3) + .16 * np.sin(3 * faz + 1.1) + .06 * np.sin(4 * faz)
    # nefes gürültüsü: temel frekans çevresinde dar bant
    g = rng.standard_normal(n).astype(np.float32)
    spec = np.fft.rfft(g); fr = np.fft.rfftfreq(n, 1 / SR)
    bant = np.exp(-((fr - f) / (f * .35)) ** 2) + .5 * np.exp(-((fr - 2 * f) / (f * .5)) ** 2) + .15 * (fr > 2500) * (fr < 7000)
    nefes = np.fft.irfft(spec * bant, n); nefes /= (np.abs(nefes).max() + 1e-9)
    x = x / 1.6 + .22 * nefes
    # zarf: yumuşak giriş, nefesle sönüş
    a = np.clip(t / .55, 0, 1) ** 1.6
    r = np.clip((sure - t) / .9, 0, 1) ** 1.3
    sallan = 1 + .08 * np.sin(2 * np.pi * .35 * t + rng.uniform(0, 6))
    return (x * a * r * sallan * siddet).astype(np.float32)


def dem(sure, f0, rng):
    n = int(sure * SR); t = np.arange(n) / SR
    y = np.zeros(n, np.float32)
    for k, (m, g) in enumerate([(1, .5), (1.5, .28), (2, .2), (3, .07), (4, .05)]):
        y += g * np.sin(2 * np.pi * f0 * m * t + rng.uniform(0, 6)) * (1 + .15 * np.sin(2 * np.pi * (.05 + .02 * k) * t))
    nefes = np.convolve(rng.standard_normal(n), np.ones(400) / 400, 'same')
    y += .08 * nefes / (np.abs(nefes).max() + 1e-9)
    return y / 1.2


def yanki(x, sure=3.8, rng=None, karisim=.38):
    rng = rng or np.random.default_rng(1)
    n = int(sure * SR); t = np.arange(n) / SR
    out = np.zeros((len(x) + n, 2), np.float32)
    for c in range(2):
        ir = rng.standard_normal(n) * np.exp(-t * 6.9 / sure)
        ir[: int(.02 * SR)] *= np.linspace(0, 1, int(.02 * SR)); ir /= np.sqrt(np.sum(ir ** 2))
        L = 1 << int(np.ceil(np.log2(len(x) + n)))
        islak = np.fft.irfft(np.fft.rfft(x[:, c], L) * np.fft.rfft(ir, L), L)[: len(x) + n]
        out[:, c] = islak * karisim
        out[: len(x), c] += x[:, c] * (1 - karisim)
    return out[: len(x)]


def uret(sure=40, makam='hicaz', tohum=3, karar=293.66):
    rng = np.random.default_rng(tohum)
    dizi = MAKAM[makam]; N = int(sure * SR)
    ney = np.zeros((N, 2), np.float32)
    t = rng.uniform(.6, 1.4); derece = 0
    while t < sure - 2.5:
        # cümle: 2-4 uzun nota, sonra nefes arası; dizide yavaş yürüyüş, karara dönme eğilimi
        for _ in range(rng.integers(2, 5)):
            adim = rng.choice([-2, -1, -1, 0, 1, 1, 2]); derece = int(np.clip(derece + adim, -1, 7))
            if rng.random() < .25: derece = max(0, derece - 2)
            yari = dizi[derece] if derece >= 0 else dizi[6] - 12
            f = karar * 2 ** (yari / 12)
            d = float(rng.uniform(2.2, 4.4)); d = min(d, sure - t - .2)
            if d < 1: break
            x = ney_nota(f, d, rng, siddet=rng.uniform(.75, 1))
            pan = rng.uniform(-.25, .25); i = int(t * SR)
            ney[i:i + len(x), 0] += x * (1 - pan); ney[i:i + len(x), 1] += x * (1 + pan)
            t += d * rng.uniform(.82, .95)
        t += rng.uniform(1.2, 2.6); derece = int(rng.choice([0, 0, 2, 4]))
    d = dem(sure, karar / 2, rng)
    mix = ney * .55 + np.stack([d, d], 1) * .30
    mix = yanki(mix, rng=rng)
    f = int(1.5 * SR); mix[:f] *= np.linspace(0, 1, f)[:, None]; mix[-f:] *= np.linspace(1, 0, f)[:, None]
    return (mix * (.5 / (np.abs(mix).max() + 1e-9))).astype(np.float32)


if __name__ == '__main__':
    from scipy.io import wavfile
    ap = argparse.ArgumentParser(); ap.add_argument('cikti'); ap.add_argument('--sure', type=float, default=40)
    ap.add_argument('--makam', default='hicaz', choices=list(MAKAM)); ap.add_argument('--tohum', type=int, default=3)
    a = ap.parse_args()
    y = uret(a.sure, a.makam, a.tohum)
    wavfile.write(a.cikti, SR, (y * 32767).astype(np.int16)); print('müzik:', a.cikti, a.sure, 'sn', a.makam)
