import os
import openai

openai.api_key = os.getenv("OPENAI_API_KEY")

def generate_caption(prompt_text, max_tokens=80):
    if not openai.api_key:
        return "OpenAI API key missing."
    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[
            {"role":"system","content":"Write social media captions with hashtags."},
            {"role":"user","content":prompt_text}
        ],
        max_tokens=max_tokens
    )
    return response['choices'][0]['message']['content'].strip()
