import zipfile, json, sys
import itertools
import os
from collections import Counter
from collections import defaultdict

import argparse
parser = argparse.ArgumentParser()
parser.add_argument('filename')
parser.add_argument('--numdp', type=int, default=None)
parser.add_argument('--output_folder', default='outputs')
args = parser.parse_args()

# load hashtags from file called ./hashtags
hashtags = []
with open('hashtags', 'r', encoding='utf-8') as f:
    for line in f:
        tag = line.strip().lower()
        if tag:
            hashtags.append(tag)
# need two counters, one for languaes and one for countries
lang_counter = defaultdict(Counter)
country_counter = defaultdict(Counter)

with zipfile.ZipFile(args.filename) as z:
    for name in z.namelist():
        with z.open(name) as f:
            for i, line in enumerate(f):
                if args.numdp is not None and i >= args.numdp:
                    break
                data = json.loads(line)
                text = data.get('text', '').lower()
                lang = data.get('lang', 'und')

                # Safely extract country_code
                place = data.get('place')
                if isinstance(place, dict):
                    country = place.get('country_code')
                else:
                    country = None

                # Search hashtags
                for hashtag in hashtags:
                    if hashtag in text:
                        lang_counter[hashtag][lang] += 1
                        if country:
                            country_counter[hashtag][country] += 1

os.makedirs(args.output_folder, exist_ok=True)
base_name = os.path.basename(args.filename)

with open(os.path.join(args.output_folder, base_name + '.lang'), 'w', encoding='utf-8') as f:
    json.dump(lang_counter, f)

with open(os.path.join(args.output_folder, base_name + '.country'), 'w', encoding='utf-8') as f:
    json.dump(country_counter, f)
