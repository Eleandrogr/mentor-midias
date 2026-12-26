# na raiz do repo; gerar.py antes (e materiais.py para as planilhas)
D=pautas/2026-12-27/v1
set -e
python3 ferramentas/render.py $D/p1/story.html $D/p1/story.png 1080 1920
python3 ferramentas/capa.py $D/p2/capa.json $D/p2/capa.png
for n in 4 5; do python3 ferramentas/render.py $D/p2/s$n.html $D/p2/s$n.png 1080 1350; done
python3 ferramentas/reel.py $D/p3/reel.html $D/p3/reel.mp4 --semente 3581
for n in 2 3; do python3 ferramentas/reel.py $D/p2/s$n.html $D/p2/ig_s$n.mp4 --h 1350 --semente 3580; done
python3 ferramentas/reel.py $D/p2/video.html $D/p2/facebook.mp4 --semente 3580
python3 ferramentas/reel.py $D/p2/video.html $D/p2/linkedin.mp4 --h 1350 --semente 3580
