import google.generativeai as genai
import os
from utils.prompts import interview_prompt

def get_interview_chain():

    genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

    model = genai.GenerativeModel("gemini-2.5-flash")

    def run(resume):
        prompt = interview_prompt.format(resume=resume)
        response = model.generate_content(prompt)
        return response.text

    return run