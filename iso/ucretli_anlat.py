"""osl_anlat.py'yi ücretli (ön ödemeli) anahtarla ve Pro ses modeliyle çalıştırır; ücretsiz hak bitince kullan. Flash'ın günlük 100 isteğinden ayrı hakkı var.
python iso/ucretli_anlat.py <ad> <klasör> [tr]"""
import os, sys, runpy
B = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, B); import tilavet as tv
Y = next(y for y in (os.path.join(B, "..", *q, "GoJump", "imza", "google", "gemini_key.txt") for q in (("..", "..", "OYUN"), ("..",))) if os.path.exists(y))
bos = tv.anahtar_listesi(); A = [q for q in open(Y).read().split() if q not in bos][:1]; assert A, "ücretli anahtar yok"
tv.anahtar_listesi = lambda: A; tv.TTS_MODEL = "gemini-2.5-pro-preview-tts"; runpy.run_path(B + "/osl_anlat.py", run_name="__main__")
