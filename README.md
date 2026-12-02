# Coronavirus twitter analysis

All geotagged tweets sent in 2020 were analyzed to monitor for the spread of the coronavirus on social media.

## Background

**About the Data:**

Approximately 500 million tweets are sent everyday.
Of those tweets, about 2% are *geotagged*.
That is, the user's device includes location information about where the tweets were sent from.
The lambda server's `/data/Twitter dataset` folder contains all geotagged tweets that were sent between 2017 - 2023.
You will analyze all tweets sent in 2020 (about 1.1 billion tweets).

The tweets are stored as follows.
The tweets for each day are stored in a zip file `geoTwitterYY-MM-DD.zip`,
and inside this zip file are 24 text files, one for each hour of the day.
Each text file contains a single tweet per line in JSON format.
JSON is a popular format for storing data that is closely related to python dictionaries.


**MapReduce:**

The [MapReduce](https://en.wikipedia.org/wiki/MapReduce) procedure was used to analyze these tweets.
It is a 3 step procedure summarized in the following image:

<img src=img/mapreduce.png width=100% />

map.py for each hashtag in the `./hashtags` file,counts the number of tweets sent in each language on a particular day.


`./src/reduce.py` takes as input the outputs from the `map.py` file above and reduces them together ( should do an element-wise addition of all the counts).


**Visualizations using MatPlotLib**

### 1. Top 10 Languages Using `#coronavirus` by Count

![Top 10 Languages for #coronavirus](reduced.lang_coronavirus.png)

### 2. Top 10 Countries Using `#coronavirus`

![Top 10 Countries for #coronavirus](reduced.country_coronavirus.png)

### 3. Top 10 Languages Using `#코로나바이러스`
`#코로나바이러스` ("coronavirus" in Korean) appear less frequently across other languages as compared to the English word for cornavirus.

![Top 10 Languages for #코로나바이러스](reduced.lang_코로나바이러스.png)

### 4. Top 10 Countries Using `#코로나바이러스`

![Top 10 Countries for #코로나바이러스](reduced.country_코로나바이러스.png)

### 5. Daily Hashtag Usage Over Time in 2020
Daily tweets were tracked across all dates in 2020 where there is a sharp increase in hashtag usage in March of 20 through May of that year, corresponding with the pandemic and many people subjected to lockdowns and remote wor/school during this time.

![Daily Hashtag Usage in 2020](alternative_reduce.png)

