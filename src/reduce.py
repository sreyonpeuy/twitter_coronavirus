#!/usr/bin/env python3

import argparse
from collections import Counter, defaultdict
import json

parser = argparse.ArgumentParser()
parser.add_argument('--input_paths', nargs='+', required=True)
parser.add_argument('--output_path', required=True)
args = parser.parse_args()

total = defaultdict(Counter)

for path in args.input_paths:
    with open(path, 'r', encoding='utf-8') as f:
        data = json.load(f)
        for hashtag, counts in data.items():
            for key, count in counts.items():
                total[hashtag][key] += count

with open(args.output_path, 'w', encoding='utf-8') as f:
    json.dump(total, f)
