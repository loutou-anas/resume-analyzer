import re

# Sample skill sets (can be expanded or loaded from external files)
HARD_SKILLS = ["Python", "Excel", "logistics", "shipping", "customer service", "project management", "inventory"]
SOFT_SKILLS = ["teamwork", "communication", "problem solving", "attention to detail", "adaptability"]
ACTION_VERBS = ["led", "built", "created", "implemented", "spearheaded", "organized", "optimized", "designed", "managed"]

def extract_skills(text, skill_list):
    found = []
    text_lower = text.lower()
    for skill in skill_list:
        if skill.lower() in text_lower:
            found.append(skill)
    return found

def generate_suggestions(resume_text, jd_text):
    # Extract skills
    matched_hard = extract_skills(resume_text, HARD_SKILLS)
    matched_soft = extract_skills(resume_text, SOFT_SKILLS)
    used_verbs = extract_skills(resume_text, ACTION_VERBS)

    missing_hard = list(set(extract_skills(jd_text, HARD_SKILLS)) - set(matched_hard))
    missing_soft = list(set(extract_skills(jd_text, SOFT_SKILLS)) - set(matched_soft))

    suggestions = []

    if missing_hard:
        suggestions.append("🔧 **Missing Hard Skills**:\n- " + "\n- ".join(missing_hard))
    if missing_soft:
        suggestions.append("🧠 **Missing Soft Skills**:\n- " + "\n- ".join(missing_soft))
    if not used_verbs:
        suggestions.append("💡 Add strong action verbs like:\n- " + ", ".join(ACTION_VERBS[:5]))

    if not suggestions:
        return "✅ Your resume covers all essential skills from the job description. Great job!"
    
    return "\n\n".join(suggestions)
