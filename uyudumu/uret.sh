#!/bin/sh
# sh uyudumu/uret.sh <ad>... : her video için ses + görüntü -> uyudumu/cikti/<ad>.mp4 (sırayla, düşük öncelik)
cd "$(dirname "$0")/.." || exit 1; export PYTHONIOENCODING=utf-8
export FFMPEG="${FFMPEG:-$(python -c 'import imageio_ffmpeg;print(imageio_ffmpeg.get_ffmpeg_exe())')}"
for a in "$@"; do nice -n 10 python uyudumu/ses.py "$a" || { echo "KALDI $a"; continue; }
[ -n "$YALNIZ_SES" ] || nice -n 10 node uyudumu/cek.js "$a" "${ISCI:-3}"; done
