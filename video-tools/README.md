# How the training videos, front-page animation and app pictures are made (Dec 24, 2026)

Everything is recorded from a private copy of the app (v2 build, PostgreSQL on port 5544, port 3200) with a sample city. Nothing touches staging, the demo or the live app.

1. `app.sh seed` once (fills in the sample city), then `app.sh run`; `smtp.py` catches the emails.
2. `seed.py` makes the starting points; `snap.sh save|load NAME` keeps them.
3. `go.py 3` records video 3 (scripts are in `scripts1.py` and `scripts2.py`; each `|` in the words marks where a click happens). Record 3 to 10 in order, then 1.
4. `ren.py 3` draws it: voice (Kokoro, "af_heart", natural speed; Brian picked her Dec 24), original music from `music.py`, green click circles, captions (.srt).
5. `hero.py` + `ren.py 99` = the front-page animation. `web.py` + `scan.py` = the website's app pictures.
iPad pictures: push branch layout-check on auctrail-ipad; results land on layout-check-result.
The "photos" of the truck, generator and switches are computer-drawn (`pretend-photos.html`).

Video 11, Pickup (Dec 25): `app.sh seed`, `app.sh run`, `seed11.py`, then `go.py 11` and `ren.py 11`. Its script is `scripts3.py`. It needs app version 2.49.0 or later. The voice is "Heart" (af_heart) at normal speed for all videos.
