#!/bin/sh
# usage: mix.sh silent_or_music_video.mp4 vo.wav final.mp4
ffmpeg -y -v error -i "$1" -i "$2" -filter_complex "[1:a]aresample=44100,apad=pad_dur=10,asplit[v][k];[0:a]volume=0.45[m];[m][k]sidechaincompress=threshold=0.05:ratio=5:attack=15:release=250[d];[d][v]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5[a]" -map 0:v -map "[a]" -shortest -c:v copy -c:a aac -b:a 192k -ar 44100 -movflags +faststart "$3"
