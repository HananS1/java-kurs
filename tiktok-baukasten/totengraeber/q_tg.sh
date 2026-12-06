#!/bin/bash
cd "$(dirname "$0")"
pgrep Xvfb >/dev/null || (Xvfb :99 -screen 0 1280x720x24 >/dev/null 2>&1 &); sleep 2
export DISPLAY=:99 PCT=75
HK="env TJOB=TOTENGRÄBER OUTDIR=$PWD/hook_tg blender -b -P hook.py -- anim"
EN="env TJOB=TOTENGRÄBER END=1 ENDDU=1 ENDSPIN=50.89 ENDDUR=2.14 ENDN=10 OUTDIR=$PWD/end_tg blender -b -P hook.py -- anim"
ST="blender -b -P story_tg.py -- anim"
($HK 0 226 > qt0.log 2>&1; $ST 226 1527 > qt0b.log 2>&1; $EN 1527 1800 > qt0c.log 2>&1) &
($EN 1527 1800 > qt1.log 2>&1; $ST 226 1527 > qt1b.log 2>&1; $HK 0 226 > qt1c.log 2>&1) &
($ST 226 1527 > qt2.log 2>&1; $HK 0 226 > qt2b.log 2>&1; $EN 1527 1800 > qt2c.log 2>&1) &
($ST 880 1527 > qt3.log 2>&1; $ST 226 1527 > qt3b.log 2>&1; $EN 1527 1800 > qt3c.log 2>&1; $HK 0 226 > qt3d.log 2>&1) &
wait; echo TGDONE $(date +%T)
