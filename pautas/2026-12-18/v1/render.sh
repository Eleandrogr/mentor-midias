# na raiz do repo; gerar.py antes
D=pautas/2026-12-18/v1
set -e
python3 ferramentas/reel.py $D/p3/reel.html $D/p3/reel.mp4 --semente 3613
for n in 2 3; do python3 ferramentas/reel.py $D/p2/s$n.html $D/p2/ig_s$n.mp4 --h 1350 --semente 3612; done
python3 ferramentas/reel.py $D/p2/video.html $D/p2/facebook.mp4 --semente 3612
python3 ferramentas/reel.py $D/p2/video.html $D/p2/linkedin.mp4 --h 1350 --semente 3612
