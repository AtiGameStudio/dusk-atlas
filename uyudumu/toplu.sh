cd /c/Users/Samet/Desktop/Development/dusk-atlas-main
export FFMPEG="C:/Users/Samet/AppData/Local/Programs/Python/Python311/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v7.1.exe"
for a in "$@"; do UCRETLI=1 python uyudumu/ses.py $a > uyudumu/cikti/ses_$a.txt 2>&1 && touch uyudumu/cikti/ses_$a.ok || echo "SES KALDI $a"; done &
for a in "$@"; do for i in $(seq 200); do [ -f uyudumu/cikti/ses_$a.ok ] && break; sleep 3; kill -0 $! 2>/dev/null || [ -f uyudumu/cikti/ses_$a.ok ] || break; done; [ -f uyudumu/cikti/ses_$a.ok ] && node uyudumu/cek.js $a 3; done; wait
