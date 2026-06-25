import praw

from src.models.tweet import Tweet

reddit = praw.Reddit(

    client_id="YOUR_ID",

    client_secret="YOUR_SECRET",

    user_agent="market-intelligence"

)

def collect_posts(subreddit, limit=100):

    tweets=[]

    sub = reddit.subreddit(subreddit)

    for post in sub.hot(limit=limit):

        tweets.append(

            Tweet(

                id=post.id,

                text=post.title + "\n" + post.selftext,

                username=str(post.author),

                created_at=post.created_utc,

                likes=post.score,

                replies=post.num_comments,

                reposts=0,

                source="reddit"

            )

        )

    return tweets