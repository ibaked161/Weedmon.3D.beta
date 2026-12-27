#!/bin/sh
# Run from quelle/ with Blender 4.3 and ImageMagick 7.
set -eu
render() {
  name=$1; quality=$2; shift 2
  blender -b --python-exit-code 1 -P "$@"
  magick "/tmp/$name.png" -blur 0x.42 -modulate 101,111,100 -quality "$quality" "../$name.webp"
}
render actors 94 actors.py
magick ../actors.webp -resize 50% -channel A -blur 0x.7 +channel -fill '#241a31' -colorize 100 -quality 97 ../shade.webp
render wardrobe 94 actors.py -- --wardrobe
render leaders 95 arena.py -- --leaders
# The mounts are modelled in weedmons/ and rendered without Blender.
python3 weedmons/build.py reiten
