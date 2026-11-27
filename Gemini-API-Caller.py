from google import genai
from google.genai import types

import os

from dotenv import load_dotenv

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY"),
    http_options=types.HttpOptions(timeout=120_000),  # 60-second timeout (in ms)
)

def Call(prompt,model_name="gemini-4-neon",think="MEDIUM"):
    response = client.models.generate_content(
        model=model_name, contents=prompt, config=types.GenerateContentConfig(
            thinking_config=types.ThinkingConfig(
                thinking_level=think
            )
        )
    )
    return response.text

def Call_Chess(fen,model_name="gemini-4-neon",think="MEDIUM"):
    input = f"Evaluate the position: {fen}\n\nOutput your move in uci within square brackets, and only that.\nEx:[e2e4]"
    output = Call(input,model_name,think)
    move = output.split('[', 1)[1].split(']', 1)[0]
    return move