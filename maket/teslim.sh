#!/bin/bash
# FFMPEG=... bash maket/teslim.sh <görüntü.mp4> <ses.wav> <altyazı.ass> <çıktı.mp4> : ses + altyazı ekler (yazı tipi iso/lib/yazi)
set -e; K="$(cd "$(dirname "$0")/.." && pwd)"; D="$(mktemp -d)"; cp "$3" "$D/a.ass"; cp "$K/iso/lib/yazi/BreeSerif.ttf" "$D/"; G="$(realpath "$1")"; W="$(realpath "$2")"; C="$(realpath -m "$4")"; cd "$D"
nice -n 15 "$FFMPEG" -v error -y -i "$(cygpath -m "$G" 2>/dev/null || echo "$G")" -i "$(cygpath -m "$W" 2>/dev/null || echo "$W")" -vf "ass=a.ass:fontsdir=." -c:v libx264 -crf 17 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart "$(cygpath -m "$C" 2>/dev/null || echo "$C")"; echo "tamam $4"
