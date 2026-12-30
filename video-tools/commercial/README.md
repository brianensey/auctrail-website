# Surtrail commercial (20 seconds) and YouTube banner, Dec 29, 2026
Copy this folder to /home/claude/media/ad (the scripts use that path).
- scene.html: every scene, drawn in code; `draw(t)` shows second t. im/ has the app and iPad pictures
- sound.py: the voice lines and the original music, makes mix.wav; then loudnorm I=-15 TP=-1.5 to mix2.wav
- film.py: `film.py look 1.5 6.2` takes sample frames, `film.py 0 300 a.mp4` and `film.py 300 600 b.mp4` render; join with ffmpeg concat and mix2.wav
- banner.py: both YouTube banners, 2560x1440
