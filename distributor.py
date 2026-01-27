import tweepy
import praw
import wordpress_xmlrpc
from wordpress_xmlrpc.methods.posts import NewPost
from wordpress_xmlrpc import Client
import config

# Twitter
auth = tweepy.OAuth1UserHandler(
    config.TWITTER_API_KEY, config.TWITTER_API_SECRET,
    config.TWITTER_ACCESS_TOKEN, config.TWITTER_ACCESS_SECRET
)
twitter_api = tweepy.API(auth)

# Reddit
reddit = praw.Reddit(
    client_id=config.REDDIT_CLIENT_ID,
    client_secret=config.REDDIT_CLIENT_SECRET,
    user_agent=config.REDDIT_USER_AGENT
)

# Blog
blog_client = Client(config.BLOG_URL, config.BLOG_USERNAME, config.BLOG_PASSWORD)

def distribute_content(optimized_content):
    # Post to X
    try:
        twitter_api.update_status(optimized_content["x"])
        print("Posted to Twitter")
    except Exception as e:
        print(f"Twitter error: {e}")
    
    # Post to Reddit (assume a subreddit)
    try:
        subreddit = reddit.subreddit("test")  # Change to actual
        subreddit.submit(optimized_content["reddit"]["title"], selftext=optimized_content["reddit"]["body"])
        print("Posted to Reddit")
    except Exception as e:
        print(f"Reddit error: {e}")
    
    # Post to Blog
    try:
        post = wordpress_xmlrpc.methods.posts.NewPost()
        post.title = optimized_content["reddit"]["title"]
        post.content = optimized_content["blog"]
        post.post_status = 'publish'
        blog_client.call(NewPost(post))
        print("Posted to Blog")
    except Exception as e:
        print(f"Blog error: {e}")
    
    return "Distribution completed"