from ntscraper import Nitter

def get_tweets():
    # 1. Initialize the scraper
    scraper = Nitter()

    # 2. Search for tweets (No login required)
    # mode='term' searches for keywords
    tweets_data = scraper.get_tweets(
        'corona virus', 
        mode='term', 
        number=10, 
        since="2019-08-01", 
        until="2020-02-28"
    )

    # 3. Extract text from the results
    # tweets_data is a dictionary; actual tweets are in the 'tweets' key
    text_tweets = [[tweet['text']] for tweet in tweets_data['tweets']]

    print(text_tweets)

if __name__ == "__main__":
    get_tweets()
