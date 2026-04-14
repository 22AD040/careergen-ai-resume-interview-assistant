import google.generativeai as genai
import os
from utils.prompts import resume_prompt

def get_resume_chain():

    genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

    model = genai.GenerativeModel("gemini-2.5-flash")

    def run(data):
        prompt = resume_prompt.format(data=data)
        response = model.generate_content(prompt)
        return response.text

    return run