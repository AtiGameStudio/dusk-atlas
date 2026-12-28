"""FFMPEG=.. python maket/kesme_duzelt.py <giriş.mp4> <çıktı.mp4> <kesme sn,...> [w h fps]
Kamera kesmelerinde hareket bulanıklığı iki planı karıştırır; kesmenin iki yanındaki kareyi komşu net kareyle değiştirir."""
import sys, os, math, subprocess
F = os.environ['FFMPEG']; g, c = sys.argv[1:3]; w, h, fps = (list(map(int, sys.argv[4:7])) + [1080, 1920, 24][len(sys.argv[4:7]):]); N = w * h * 3 // 2
D = {}
for t in map(float, sys.argv[3].split(',')): n = math.ceil(t * fps - 1e-6); D[n - 1] = n - 2; D[n] = n + 1
o = subprocess.Popen([F, '-v', 'error', '-i', g, '-f', 'rawvideo', '-pix_fmt', 'yuv420p', '-'], stdout=subprocess.PIPE); y = subprocess.Popen([F, '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'yuv420p', '-s', f'{w}x{h}', '-r', str(fps), '-i', '-', '-c:v', 'libx264', '-crf', '14', '-preset', 'medium', c], stdin=subprocess.PIPE)
oku = lambda: o.stdout.read(N); onc = None; k = oku(); i = 0
while len(k) == N:
    s = oku(); r = D.get(i); y.stdin.write(k if r is None else (onc if r < i else (s if len(s) == N else k))); onc = k; k = s; i += 1
y.stdin.close(); y.wait(); print(i, 'kare,', len(D), 'değişti')
