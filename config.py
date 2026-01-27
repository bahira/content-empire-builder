# Configuration file
import os

# AI API Keys
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "your-openai-key")

# GitHub
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN", "your-github-token")
REPO_NAME = os.getenv("REPO_NAME", "yourusername/content-empire-builder")

# Platforms
TWITTER_API_KEY = os.getenv("TWITTER_API_KEY", "your-twitter-key")
TWITTER_API_SECRET = os.getenv("TWITTER_API_SECRET", "your-twitter-secret")
TWITTER_ACCESS_TOKEN = os.getenv("TWITTER_ACCESS_TOKEN", "your-access-token")
TWITTER_ACCESS_SECRET = os.getenv("TWITTER_ACCESS_SECRET", "your-access-secret")

REDDIT_CLIENT_ID = os.getenv("REDDIT_CLIENT_ID", "your-reddit-client-id")
REDDIT_CLIENT_SECRET = os.getenv("REDDIT_CLIENT_SECRET", "your-reddit-secret")
REDDIT_USER_AGENT = os.getenv("REDDIT_USER_AGENT", "ContentEmpireBuilder")

# Blog
BLOG_URL = os.getenv("BLOG_URL", "https://yourblog.com/xmlrpc.php")
BLOG_USERNAME = os.getenv("BLOG_USERNAME", "your-username")
BLOG_PASSWORD = os.getenv("BLOG_PASSWORD", "your-password")

# Monetization
AFFILIATE_LINKS = os.getenv("AFFILIATE_LINKS", ["link1", "link2"]).split(",") if os.getenv("AFFILIATE_LINKS") else ["link1", "link2"]
ADSENSE_ID = os.getenv("ADSENSE_ID", "your-adsense-id")