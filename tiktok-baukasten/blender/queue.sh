#!/bin/bash
cd "$(dirname "$0")"
export DISPLAY=:99
while pgrep -f "hook.py -- anim" >/dev/null; do sleep 30; done
run2(){ # $1=cmdprefix  $2=f0 $3=f1
  local mid=$(( ($2+$3)/2 ))
  eval "$1 $2 $mid" > q_$2.log 2>&1 &
  eval "$1 $mid $3" > q_$mid.log 2>&1 &
  wait
}
run2 "blender -b -P hook.py -- anim" 0 226; echo "hook done $(date +%T)"
run2 "PCT=75 blender -b -P world.py -- A anim" 226 405;   echo "A done $(date +%T)"
run2 "PCT=75 blender -b -P world.py -- E anim" 1011 1222; echo "E done $(date +%T)"
run2 "PCT=75 blender -b -P world.py -- F anim" 1222 1376; echo "F done $(date +%T)"
run2 "PCT=75 END=1 blender -b -P hook.py -- anim" 1668 1782; echo "END done $(date +%T)"
echo ALLDONE
