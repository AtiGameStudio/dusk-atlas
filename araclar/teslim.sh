#!/bin/bash
# bash araclar/teslim.sh <video.mp4> <klasör> [kare=16] : bitmiş videodan kare tablosu (<klasör>/sheet.jpg), süre/ses ölçümü ve 25 MB altı IG kopyası (<video>_ig.mp4). nice KULLANMA: Windows verimlilik moduna alıp 8 kat yavaşlatıyor
[ -s "$1" ] || { echo "video yok: $1"; exit 1; }
v=$1; k=$2; n=${3:-16}; mkdir -p "$k"; rm -f "$k"/*.png; L=$("$FFMPEG" -hide_banner -i "$v" 2>&1 | grep -oP 'Duration: \K[\d:.]+' | awk -F: '{print $1*3600+$2*60+$3}')
for i in $(seq 0 $((n-1))); do t=$(python -c "print(round($L*($i+.5)/$n,2))"); "$FFMPEG" -v error -ss $t -i "$v" -frames:v 1 -vf scale=270:-1 "$k/k_$t.png" & done; "$FFMPEG" -hide_banner -i "$v" -vn -af volumedetect -f null - 2>&1 | grep -E "mean|max_v" &
[ -n "$IGYOK" ] || "$FFMPEG" -v error -y -i "$v" -c:v libx264 -preset veryfast -crf 25 -maxrate 2700k -bufsize 5M -c:a aac -b:a 128k -movflags +faststart "${v%.mp4}_ig.mp4" & wait; python araclar/kare_tablosu.py "$k" 8 230; echo "süre $L"; ls -la "${v%.mp4}"*
