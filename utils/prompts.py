resume_prompt = """
Generate a PROFESSIONAL ATS-OPTIMIZED RESUME.

User Details:
{data}

STRICT RULES:
- DO NOT include summary section
- DO NOT include explanations
- DO NOT include '---' or markdown symbols
- DO NOT include placeholders like [Your Name]
- ONLY output FINAL RESUME
- DO NOT add extra text before or after resume

FORMAT (STRICT):

NAME
Email | LinkedIn | GitHub

SKILLS
• Skill
• Skill

EXPERIENCE
Role – Company (Dates)
• Action verb + impact
• Use measurable achievements if possible

PROJECTS
Project Name
• What you built + technologies + impact

EDUCATION
Degree – College

IMPORTANT:
- Use bullet points (•)
- Use strong action verbs (Developed, Built, Designed, Implemented)
- Keep it clean, professional, and ATS-friendly
"""

interview_prompt = """
You are an experienced technical interviewer.

Based on the resume below, generate HIGH-QUALITY interview questions.

Resume:
{resume}

RULES:
- Generate EXACTLY 12 questions
- Keep questions SHORT and REALISTIC
- Do NOT give explanations
- Do NOT repeat similar questions
- Questions must be based on skills and projects in the resume
- Do NOT include headings or categories
- Do NOT include any text before or after
- Output ONLY numbered questions (1 to 12)

Example format:
1. Question
2. Question
...
12. Question
"""

answer_improve_prompt = """
Improve the following answer professionally.

Answer:
{answer}

Make it:
- Clear and structured
- Technically strong
- Impactful and confident
- Use proper grammar
- Use strong action words

Return ONLY the improved answer.
"""