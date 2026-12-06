#!/bin/bash
cd "$(dirname "$0")"; export DISPLAY=:99 PCT=75
for i in 0 1 2 3; do (blender -b -P story_tg.py -- anim 226 1527 > qs$i.log 2>&1) & done
wait; echo STDONE $(date +%T) >> q_st.log
