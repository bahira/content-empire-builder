def optimize_content(content):
    # content is dict with article, image_prompt, post
    
    # For X (Twitter): Shorten post to 280 chars, add hashtags
    x_post = content["post"][:270] + " #ViralContent"
    
    # For Reddit: Format as markdown, add title
    reddit_title = "Viral: " + content["post"][:50]
    reddit_body = f"# {reddit_title}\n\n{content['article']}\n\n![Image]({content['image_prompt']})"
    
    # For Blog: Full article with image
    blog_content = f"<h1>{reddit_title}</h1><p>{content['article']}</p><img src='{content['image_prompt']}' alt='Generated Image'>"
    
    return {
        "x": x_post,
        "reddit": {"title": reddit_title, "body": reddit_body},
        "blog": blog_content
    }