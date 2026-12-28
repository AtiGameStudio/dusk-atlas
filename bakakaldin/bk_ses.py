"""bk_top sesi: sekme anlarında top sesi, sokak uğultusu, ilk/son kare geçişinde tık. python bakakaldin/bk_ses.py <cikti.wav>"""
import json, sys, wave, os
import numpy as np
c = json.load(open(os.path.join(os.path.dirname(__file__), '../iso/sahneler/bk_top.json'), encoding='utf-8')); SR = 48000; r = np.random.default_rng(4); n = int(c['sure'] * SR); y = np.zeros(n)
def koy(t, s): i = int(t * SR); s = s[:n - i]; y[i:i + len(s)] += s
def top(f):
    t = np.arange(int(.32 * SR)) / SR; return .62 * np.sin(2 * np.pi * (f * t + 38 * (1 - np.exp(-t * 28)) / 28)) * np.exp(-t * 17) + .16 * np.convolve(r.normal(size=len(t)), np.ones(9) / 9, 'same') * np.exp(-t * 95)
for i, s in enumerate(c['sekme']): koy(s, top(122 + (i * 37 % 5) * 5))
for i, s in enumerate(c['goster']):
    t = np.arange(int(.09 * SR)) / SR; koy(s, .4 * np.sin(2 * np.pi * (820 if i % 2 else 560) * t) * np.exp(-t * 60))
f = np.fft.rfft(r.normal(size=n)); q = np.fft.rfftfreq(n, 1 / SR); u = np.fft.irfft(f / np.maximum(q, 60) ** .9 * (q < 2500), n)  # periyodik: başa sararken dikiş yok
y += .022 * u / u.std(); y = np.tanh(y); y *= .82 / abs(y).max()
with wave.open(sys.argv[1], 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((y * 32767).astype('<i2').tobytes())
