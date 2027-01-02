# How the Surtrail training videos are made (Dec 29, 2026, app version 2.92.1)

Everything is recorded from a private copy of the app with a made-up city (City of Riverton). Nothing touches staging, the demo or the live app. The older scripts (2.47.0 to 2.51.0) are in `old/`.

## Setting it up
1. Copy v2/ of the auctrail repo to /home/claude/t. In that copy only: `xlsx` 0.18.5 from npm, `next/font/local` with the file from `@fontsource-variable/inter-tight`, and take `output: "standalone"` out of next.config.ts. `npm install`, `npm run build`. Never commit that to the app.
2. PostgreSQL 16 on port 5544, socket in /tmp, data in /home/claude/media/pg, database `v`. pip: kokoro-onnx, aiosmtpd, soundfile, opencv-python-headless, openpyxl.
3. Voice files kokoro-v1.0.onnx and voices-v1.0.bin: github.com/thewh1teagle/kokoro-onnx, release model-files-v1.0, into media/tts.
4. `app.sh seed`, open /login once, wait for "Demo data reset", `snap.sh save demo`, `app.sh run`, `smtp.py` (catches the emails), `seal.py`, `seed.py`.
5. The truck's photos (media/three/truck-front, truck-bed, truck-grille .jpg) are the sample photo PW-01482 and two crops of it. iPad pictures: shots/land-*.png on layout-check-result in auctrail-ipad, rows 611 to 1749, saved as media/ipad/L-NAME.png.

## Making them
- `go.py 3 4 5 6 7 8 9 10 11` in that order (each one starts where the last one ended), then `go.py 1 2`. Scripts: `scripts_a.py` (1 to 6) and `scripts_b.py` (7 to 11); each `|` in the words marks where a click happens. Shared pieces: `kit.py`.
- `sheet.py N` puts each step's picture next to its words. Look at it BEFORE drawing.
- `ren.py N` draws it: Heart voice (af_heart), original music from `music.py` at -17 dB, click circles, captions. `ren.py sound N` redoes only the sound.
- `thumbs.py` makes the thumbnails, `youtube.py` the titles, descriptions, chapter times and tags, `check.py` the length, sound level and captions check.
- `shot.py SNAP /page ...` takes pictures of pages; `tag:PW-01482` opens an asset.

Not real in the videos, on purpose: the VIN lookup's answer, the open drop-down lists, the mail window around the real emails, the Excel picture and the Scan picture.

## 4K (Dec 29, 2026)
Screens are recorded at 3x (4608x2592) and drawn at 3840x2160 (K in ren.py). If media/cap1080 and media/out hold an earlier version, ren.py keeps its timing and sound, so its captions still fit, and writes to media/out4k. Zooms keep the page's whole column in view. About 4 to 9 minutes a video. The commercial in 4K: commercial/scene4.html and film4.py, pictures in im4.

## Front-page animation (Dec 30, 2026)
After `seed.py`: `python3 hero.py`, `python3 ren.py 99`, `./hero_web.sh /path/to/new-site/img` (writes front-page.mp4 and front-page.jpg, 43 seconds, 1600x1010). Dark look, silent, six stages. LOGO in eng.py points at video-tools/logo-dark.svg; no voice files are needed.

## Website pictures (Dec 30, 2026)
After `seed.py`: `python3 web_shots.py OUTDIR` takes all 11 app pictures for new-site/img (2160x1350, dark look). iPad pictures: shots/land-*.png on layout-check-result in auctrail-ipad, rows 642 to 2149.

## Video 11 changed without recording it again (Jan 2, 2027)
The iPad app came out, so two spoken lines and one caption changed. `patch11/make.py` rebuilds the whole soundtrack from the .srt (voice and music come out the same as before) and `patch11/pic.py` swaps the caption in the finished 4K file. Same idea works for any small wording change. Needs old.mp4 and old.srt in /home/claude/v11.
