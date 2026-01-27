import openai
import config
from PIL import Image
import requests
from io import BytesIO

openai.api_key = config.OPENAI_API_KEY

def generate_content(topic="trending topic"):
    # Generate article
    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[
            {"role": "system", "content": "You are a viral content creator."},
            {"role": "user", "content": f"Write a short viral article on {topic}."}
        ]
    )
    article = response.choices[0].message.content
    
    # Generate image prompt
    image_prompt = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[
            {"role": "user", "content": f"Create a DALL-E prompt for an image related to {topic}."}
        ]
    ).choices[0].message.content
    
    # Generate image (placeholder, in real use call DALL-E API)
    # For now, use a placeholder image or download a stock one
    # image = generate_image(image_prompt)
    
    # Generate post
    post = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[
            {"role": "user", "content": f"Create a short post for social media on {topic}."}
        ]
    ).choices[0].message.content
    
    return {
        "article": article,
        "image_prompt": image_prompt,
        "post": post
    }

# Placeholder for image generation
def generate_image(prompt):
    # In real implementation, use DALL-E
    # response = openai.Image.create(prompt=prompt, n=1, size="512x512")
    # image_url = response['data'][0]['url']
    # image = Image.open(BytesIO(requests.get(image_url).content))
    # return image
    return None