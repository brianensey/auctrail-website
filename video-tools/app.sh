#!/bin/bash
# app.sh seed|run  -- private local copy for recording
cd /home/claude/t
pkill -f "next start -p 3200" ; pkill -f "next-server" ; sleep 1
export DATABASE_URL="postgres://postgres@127.0.0.1:5544/v" UPLOAD_DIR=/home/claude/media/uploads APP_URL=http://localhost:3200
if [ "$1" = seed ]; then export DEMO_MODE=true; else export SMTP_HOST=127.0.0.1 SMTP_PORT=2525 SMTP_USER=x SMTP_PASS=x MAIL_FROM="Auctrail <support@auctrail.com>"; fi
setsid nohup npx next start -H 127.0.0.1 -p 3200 > /home/claude/media/app.log 2>&1 &
