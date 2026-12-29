#!/bin/sh
# contact sheet of frames_still/ : sh sheet.sh out.jpg cols
n=$(ls frames_still | wc -l); r=$(( (n + $2 - 1) / $2 )); ffmpeg -y -v error -i frames_still/%03d.jpg -vf "scale=360:-1,tile=$2x$r" -frames:v 1 $1
