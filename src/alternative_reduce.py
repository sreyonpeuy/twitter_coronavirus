#!/usr/bin/env python3

import argparse
from collections import defaultdict
from datetime import datetime
import glob
import json
import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.dates as mdates
import matplotlib.pyplot as plt

parser = argparse.ArgumentParser()
parser.add_argument('--hashtags', nargs='+', required=True)
parser.add_argument('--input_folder', default='outputs')
parser.add_argument('--output_path', default='alternative_reduce.png')
args = parser.parse_args()

# hashtags to lowercase
target_tags = [tag.lower() for tag in args.hashtags]

# store counts[hashtag][date] = total_tweets_that_day
daily_counts = defaultdict(dict)

# scan .lang files in outputs/
paths = sorted(glob.glob(os.path.join(args.input_folder, '*.lang')))

for path in paths:
    # Extract '20-MM-DD'
    base = os.path.basename(path)
    date_str = base.replace('geoTwitter', '').replace('.zip.lang', '')
    day = datetime.strptime(date_str, '%y-%m-%d')

    with open(path, 'r', encoding='utf-8') as f:
        data = json.load(f)
        for tag in target_tags:
            total = sum(data.get(tag, {}).values())
            daily_counts[tag][day] = total


plt.figure(figsize=(12, 6))

for tag in target_tags:
    dates = sorted(daily_counts[tag].keys())
    counts = [daily_counts[tag][d] for d in dates]
    plt.plot(dates, counts, label=tag)


ax = plt.gca()
ax.xaxis.set_major_locator(mdates.MonthLocator())
ax.xaxis.set_major_formatter(mdates.DateFormatter('%b %Y'))

plt.xlabel('Day of Year')
plt.ylabel('# of Tweets')
plt.title('Daily Hashtag:2020')
plt.legend()
plt.tight_layout()
plt.savefig(args.output_path)
print(f'Saved {args.output_path}')
