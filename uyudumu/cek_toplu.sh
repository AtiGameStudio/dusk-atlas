# bash uyudumu/cek_toplu.sh <ad>...  hazır json+wav'dan sırayla kayıt (düşük öncelik)
cd "$(dirname "$0")/.."; export FFMPEG=$(python -c "import imageio_ffmpeg;print(imageio_ffmpeg.get_ffmpeg_exe())")
for a in "$@"; do nice -n 10 node uyudumu/cek.js $a 3; done
