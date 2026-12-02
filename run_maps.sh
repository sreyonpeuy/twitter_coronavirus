#!/bin/sh

for file in "/data/Twitter dataset"/geoTwitter20-*.zip; do
    nohup python3 src/map.py "$file" > /dev/null 2>&1 &
done
