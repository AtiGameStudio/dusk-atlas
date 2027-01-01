# bash uyudumu/onizle.sh <aralık> <ad>...  : json + ses + kare tabloları, üçerli
cd "$(dirname "$0")/.."; s=$1; shift; python uyudumu/parti3.py >/dev/null; python uyudumu/parti4.py >/dev/null; python uyudumu/parti5.py >/dev/null; python uyudumu/sessiz.py "$@" >/dev/null || exit 1
n=0; for a in "$@"; do node uyudumu/ontab.js $a $s & n=$((n+1)); [ $((n%3)) = 0 ] && wait; done; wait
