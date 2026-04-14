import re

def clean_text(text):
    """Preserve structure while cleaning"""
    text = re.sub(r'\n+', '\n', text)  
    text = re.sub(r'[ \t]+', ' ', text) 
    return text.strip()


def format_bullets(text):
    """Convert lines into bullet points"""
    lines = text.split("\n")
    formatted = []

    for line in lines:
        line = line.strip()
        if line and not line.startswith("•"):
            formatted.append(f"• {line}")
        else:
            formatted.append(line)

    return "\n".join(formatted)


def extract_sections(text):
    """Split resume into sections (basic parser)"""
    sections = {
        "summary": "",
        "skills": "",
        "projects": "",
        "experience": ""
    }

    current_section = None

    for line in text.split("\n"):
        line_lower = line.lower()

        if "summary" in line_lower:
            current_section = "summary"
        elif "skills" in line_lower:
            current_section = "skills"
        elif "project" in line_lower:
            current_section = "projects"
        elif "experience" in line_lower:
            current_section = "experience"

        if current_section:
            sections[current_section] += line + "\n"

    return sections


def parse_resume(text):
    """Main parser function"""
    cleaned = clean_text(text)
    sections = extract_sections(cleaned)

   
    sections["skills"] = format_bullets(sections["skills"])
    sections["projects"] = format_bullets(sections["projects"])
    sections["experience"] = format_bullets(sections["experience"])

    return sections