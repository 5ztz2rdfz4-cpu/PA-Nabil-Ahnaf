#!/bin/sh
# Perlu Node 22+ dan ffmpeg. HyperFrames dipasang ke folder ini.
set -e
npm i hyperframes@0.10.68
for r in h v; do rm -rf $r/assets; cp -r assets $r/assets; (cd $r && npx --prefix .. hyperframes render -f 60 -q delivery -w 4 -o ../$r.mp4); done
