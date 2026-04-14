import google.generativeai as genai
import os
from utils.prompts import answer_improve_prompt

def get_answer_chain():

    genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

    model = genai.GenerativeModel("gemini-2.5-flash")

    def run(answer):
        prompt = answer_improve_prompt.format(answer=answer)
        response = model.generate_content(prompt)
        return response.text

    return run