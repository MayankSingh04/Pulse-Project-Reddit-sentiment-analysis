import os
import praw
import json
from kafka import KafkaProducer

def json_serializer(data):
    return json.dumps(data).encode("utf-8")

producer = KafkaProducer(
    bootstrap_servers=['redpanda:29092'],
    value_serializer=json_serializer
)

# Initialize the Reddit client using credentials from environment variables
reddit = praw.Reddit(
    client_id=os.environ.get("REDDIT_CLIENT_ID"),
    client_secret=os.environ.get("REDDIT_CLIENT_SECRET"),
    user_agent=os.environ.get("REDDIT_USER_AGENT"),
)

# Choose a subreddit to monitor
subreddit = reddit.subreddit("worldnews")

if __name__ == "__main__":
    print("Data Ingestor started. Streaming comments from Reddit...")
    # Stream new comments as they are posted
    for comment in subreddit.stream.comments(skip_existing=True):
        try:
            # Prepare the data payload
            data = {
                "author": comment.author.name if comment.author else "N/A",
                "source_text": comment.body,
                "link": f"https://reddit.com{comment.permalink}"
            }

            topic_name = 'user-data'
            print(f"--- New Comment from r/{subreddit.display_name} ---")
            print(json.dumps(data, indent=2))

            # Send the data to the Redpanda topic
            producer.send(topic_name, data)

        except Exception as e:
            print(f"An error occurred: {e}")