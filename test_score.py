# test_score.py

from app.extractor import extract_text_from_pdf
from app.scorer import calculate_similarity

resume_path = "sample_resume.pdf"
jd_path = "sample_jobdesc.pdf"  # You can test with another resume file for now

resume_text = extract_text_from_pdf(resume_path)
jd_text = extract_text_from_pdf(jd_path)

similarity = calculate_similarity(resume_text, jd_text)
print(f"🔍 Resume Matching Score: {similarity}%")
