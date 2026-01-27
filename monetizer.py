import random
import config

def monetize_content(optimized_content):
    # For blog and reddit, add affiliate links
    affiliate_link = random.choice(config.AFFILIATE_LINKS)
    
    # For blog
    optimized_content["blog"] += f"\n\nCheck out this affiliate: {affiliate_link}"
    
    # For reddit
    optimized_content["reddit"]["body"] += f"\n\nAffiliate: {affiliate_link}"
    
    # For X, perhaps add in post if possible, but short
    
    # Add AdSense or something, but for simplicity, just note
    print("Monetization added")
    
    return optimized_content