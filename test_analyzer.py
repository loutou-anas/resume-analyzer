from app.extractor import extract_text_from_pdf
from app.analyzer import generate_suggestions

resume_text = extract_text_from_pdf("resume_sample_student8ea47e04a8fe67e6b7acff0000376a3b.pdf")
jd_text = extract_text_from_pdf("sample_jobdesc.pdf")

suggestions = generate_suggestions(resume_text, jd_text)
print("📢 Suggestions:\n")
print(suggestions)
