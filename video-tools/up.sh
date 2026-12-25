D=/home/claude/media/pg
su postgres -c "/usr/lib/postgresql/16/bin/pg_ctl -D $D -o '-p 5544 -k /tmp -c fsync=off' -l /tmp/pg.log -w start" >/dev/null 2>&1
pgrep -f "python3 smtp.py" >/dev/null || (setsid nohup python3 smtp.py >/tmp/smtp.log 2>&1 &)
curl -s localhost:3200/api/health | grep -q true || { ./app.sh run; sleep 4; }
curl -s localhost:3200/api/health; echo
