#!/bin/bash
cd "$(dirname "$0")"
pgrep Xvfb >/dev/null || (Xvfb :99 -screen 0 1280x720x24 >/dev/null 2>&1 &); sleep 2
export DISPLAY=:99
PCT=75 blender -b -P story.py -- anim 466 806 > qs1.log 2>&1 &
PCT=75 blender -b -P story.py -- anim 806 1285 > qs2.log 2>&1 &
PCT=75 blender -b -P story.py -- anim 1285 1625 > qs3.log 2>&1 &
PCT=75 END=1 ENDSPIN=56.0 ENDDUR=4.0 ENDN=10 blender -b -P hook.py -- anim 1625 1800 > qs4.log 2>&1 &
wait; echo STORYDONE $(date +%T)
