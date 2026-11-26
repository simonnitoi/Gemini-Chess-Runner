from google import genai

import os

from dotenv import load_dotenv

load_dotenv()

api = os.getenv("GEMINI_API_KEY")

def Call(prompt,model_name="gemini-4-neon"):
    client = genai.Client(api_key=api)
    response = client.models.generate_content(
        model=model_name, contents=prompt
    )
    return response.text

def Call_Chess(fen,model_name="gemini-4-neon"):
    input = f"Evaluate the position: {fen}\n\nOutput your move in uci within square brackets, and only that.\nEx:[e2e4]"
    output = Call(input,model_name)
    move = output.split('[', 1)[1].split(']', 1)[0]
    return move