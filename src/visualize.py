#!/usr/bin/env python3

# command line args
import argparse
parser = argparse.ArgumentParser()
parser.add_argument('--input_path', required=True)
parser.add_argument('--key', required=True)
parser.add_argument('--percent', action='store_true')
args = parser.parse_args()

# imports
import os
import json
from collections import Counter, defaultdict
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

with open(args.input_path) as f:
    counts = json.load(f)

# normalize the counts
if args.percent:
    for k in counts[args.key]:
        counts[args.key][k] /= counts['_all'][k]

# sort high to low and take top 10 but final result should be low to high
items = sorted(
    counts[args.key].items(),
    key=lambda item: (item[1], item[0]),
    reverse=True
)
top_10 = items[:10][::-1]

keys = [k for k, v in top_10]
values = [v for k, v in top_10]

# plot bar graph
plt.figure(figsize=(10, 6))
plt.bar(keys, values)
plt.xlabel('Key')
plt.ylabel('Value' if args.percent else 'Count')
plt.title(f'{args.key} ({args.input_path})')
plt.tight_layout()

clean_key = args.key.lstrip('#')
out_file = f'{args.input_path}_{clean_key}.png'
plt.savefig(out_file)
