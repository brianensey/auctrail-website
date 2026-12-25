# How the training videos, front-page animation and app pictures are made (Dec 24, 2026)

Everything is recorded from a private copy of the app (v2 build, PostgreSQL on port 5544, port 3200) with a sample city. Nothing touches staging, the demo or the live app.

1. `app.sh seed` once (fills in the sample city), then `app.sh run`; `smtp.py` catches the emails.
2. `seed.py` makes the starting points; `snap.sh save|load NAME` keeps them.
3. `go.py 3` records video 3 (scripts are in `scripts1.py` and `scripts2.py`; each `|` in the words marks where a click happens). Record 3 to 10 in order, then 1.
4. `ren.py 3` draws it: voice (Kokoro, "af_heart", natural speed; Brian picked her Dec 24), original music from `music.py`, green click circles, captions (.srt).
5. `hero.py` + `ren.py 99` = the front-page animation. `web.py` + `scan.py` = the website's app pictures.
iPad pictures: push branch layout-check on auctrail-ipad; results land on layout-check-result.
The "photos" of the truck, generator and switches are computer-drawn (`pretend-photos.html`).

Video 11, Pickup (Dec 25): `app.sh seed`, `app.sh run`, `seed11.py`, then `go.py 11` and `ren.py 11`. Its script is `scripts3.py`. It needs app version 2.51.0 or later (Buyer never came). The voice is "Heart" (af_heart) at normal speed for all videos.

## Remade Dec 25, 2026 for app version 2.50.0 (new menu order), all 11 videos

Setting it up from nothing took these steps:
- Copy v2/ of the auctrail repo to /home/claude/t. Google's font and cdn.sheetjs.com can't be reached there, so in that copy only: use `next/font/local` with the file from `@fontsource-variable/inter-tight`, and `xlsx` 0.18.5 from npm. Never commit that to the app.
- PostgreSQL on port 5544, socket in /tmp. `up.sh` starts the database, the email catcher and the app again when they've stopped.
- `app.sh seed`, wait for "Demo data reset", `snap.sh save demo`, `app.sh run`, `seed.py`.
- Photos: check/pics on branch layout-check of auctrail-ipad, plus gen2.jpg from `pretend-photos.py`. `seal.py` makes the seal.
- iPad pictures: shots/land-*.png on layout-check-result are upright with black bars. Cut out 1640 x 1138 starting at row 610 and save as media/ipad/L-NAME.png.
- Voice files kokoro-v1.0.onnx and voices-v1.0.bin: github.com/thewh1teagle/kokoro-onnx, release model-files-v1.0.

Order: `go.py 3 4 5 6 7 8 9 10`, `go.py 1 2`, `seed11.py`, `go.py 11`. Then `sheet.py N` puts every step's picture next to its words: look at that BEFORE drawing. Then `ren.py N`, one video at a time. File names start with "NEW" (set in `ren.py`, function `sound`).
