#!/bin/bash
# hero_web.sh OUTDIR -- cuts the drawn front-page animation to its window, a bit faster, small enough for the website
I=/home/claude/media/cap/v99/v.mp4; F="crop=3328:2100:256:28,setpts=PTS/1.4,scale=1600:1010:flags=lanczos"
ffmpeg -y -loglevel error -i $I -vf "$F" -r 24 -an -c:v libx264 -preset veryslow -crf 25 -pix_fmt yuv420p -movflags +faststart $1/front-page.mp4
ffmpeg -y -loglevel error -ss 9.2 -i $I -frames:v 1 -vf "crop=3328:2100:256:28,scale=1600:1010:flags=lanczos" -q:v 3 $1/front-page.jpg
