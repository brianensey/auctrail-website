#!/bin/bash
# snap.sh save|load name
cd /home/claude/media; mkdir -p snaps; P="-h /tmp -p 5544 -U postgres"
if [ $1 = save ]; then pg_dump $P -Fc v > snaps/$2.dump; rm -rf snaps/$2.up; cp -r uploads snaps/$2.up
else pg_restore $P --clean --if-exists --single-transaction -d v snaps/$2.dump; rm -rf uploads/*; cp -r snaps/$2.up/. uploads/; fi
