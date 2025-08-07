import streamlit as st
from app.scorer import calculate_similarity
from app.extractor import extract_text_from_pdf
from app.analyzer import generate_suggestions, extract_skills,ACTION_VERBS
import matplotlib.pyplot as plt
from io import BytesIO
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet
import base64

# === Skill lists (must match analyzer.py) ===
HARD_SKILLS = ["Python", "Excel", "logistics", "shipping", "customer service", "project management", "inventory"]
SOFT_SKILLS = ["teamwork", "communication", "problem solving", "attention to detail", "adaptability"]

# === Create exportable PDF ===
def create_pdf(score, suggestions, matched_hard, matched_soft, missing_hard, missing_soft):
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer)
    styles = getSampleStyleSheet()
    content = []

    content.append(Paragraph("📊 Resume Analyzer Report", styles['Title']))
    content.append(Paragraph(f"<b>🔗 Similarity Score:</b> {score}%", styles['Normal']))
    content.append(Paragraph("<b>✅ Matched Hard Skills:</b>", styles['Normal']))
    content.append(Paragraph(", ".join(matched_hard) or "None", styles['Normal']))
    content.append(Paragraph("<b>✅ Matched Soft Skills:</b>", styles['Normal']))
    content.append(Paragraph(", ".join(matched_soft) or "None", styles['Normal']))
    content.append(Paragraph("<b>❌ Missing Hard Skills:</b>", styles['Normal']))
    content.append(Paragraph(", ".join(missing_hard) or "None", styles['Normal']))
    content.append(Paragraph("<b>❌ Missing Soft Skills:</b>", styles['Normal']))
    content.append(Paragraph(", ".join(missing_soft) or "None", styles['Normal']))
    content.append(Paragraph("<b>📢 Suggestions:</b>", styles['Normal']))
    for line in suggestions.split("\n\n"):
        content.append(Paragraph(line, styles['Normal']))

    doc.build(content)
    buffer.seek(0)
    return buffer


# === Streamlit UI ===
st.set_page_config(page_title="Resume Analyzer", layout="centered")
st.title("📄 AI Resume Analyzer")
st.markdown("Upload your resume and job description (PDF) to analyze similarity, skill overlap, and get suggestions.")

# === Upload files ===
resume_file = st.file_uploader("📎 Upload Resume (PDF)", type=["pdf"])
jd_file = st.file_uploader("📎 Upload Job Description (PDF)", type=["pdf"])

if resume_file and jd_file:
    resume_text = extract_text_from_pdf(resume_file)
    jd_text = extract_text_from_pdf(jd_file)

    if not resume_text or not jd_text:
        st.error("❌ Failed to extract text from one of the PDFs.")
    else:
        # === Similarity Score ===
        score = calculate_similarity(resume_text, jd_text)
        st.metric("🔗 Resume–JD Similarity", f"{score}%")

        # === Skill Matching ===
        matched_hard = extract_skills(resume_text, HARD_SKILLS)
        matched_soft = extract_skills(resume_text, SOFT_SKILLS)
        missing_hard = list(set(extract_skills(jd_text, HARD_SKILLS)) - set(matched_hard))
        missing_soft = list(set(extract_skills(jd_text, SOFT_SKILLS)) - set(matched_soft))
        used_verbs = extract_skills(resume_text, ACTION_VERBS)


        # === Pie Chart ===
        st.subheader("📈 Skill Overlap Visualization")
        labels = ['Matched', 'Missing']
        hard_data = [len(matched_hard), len(missing_hard)]
        soft_data = [len(matched_soft), len(missing_soft)]

        fig, ax = plt.subplots()
        ax.pie(hard_data, labels=labels, autopct='%1.1f%%', startangle=90)
        ax.set_title("🎯 Hard Skill Match")
        st.pyplot(fig)

        fig2, ax2 = plt.subplots()
        ax2.pie(soft_data, labels=labels, autopct='%1.1f%%', startangle=90)
        ax2.set_title("🧠 Soft Skill Match")
        st.pyplot(fig2)


        # Bar Chart: Hard and Soft Skills
        fig, ax = plt.subplots()
        categories = ["Matched Hard", "Missing Hard", "Matched Soft", "Missing Soft"]
        values = [len(matched_hard), len(missing_hard), len(matched_soft), len(missing_soft)]
        ax.bar(categories, values, color=["green", "red", "blue", "orange"])
        ax.set_ylabel("Skill Count")
        ax.set_title("🧠 Skill Match Summary")
        st.pyplot(fig)

        # Pie Chart: Action Verbs
        st.subheader("📊 Action Verbs Used")
        verb_count = len(used_verbs)
        verb_labels = ["Used", "Not Used"]
        verb_sizes = [verb_count, len(ACTION_VERBS) - verb_count]
        fig2, ax2 = plt.subplots()
        ax2.pie(verb_sizes, labels=verb_labels, autopct='%1.1f%%', colors=["purple", "lightgray"], startangle=90)
        ax2.axis("equal")
        st.pyplot(fig2)


        # === Suggestions ===
        st.subheader("📢 Suggestions")
        suggestions = generate_suggestions(resume_text, jd_text)
        st.markdown(f"```markdown\n{suggestions}\n```")

        # === Export PDF Report ===
        st.subheader("📥 Export Report")
        if st.button("📄 Download PDF Report"):
            pdf_buffer = create_pdf(score, suggestions, matched_hard, matched_soft, missing_hard, missing_soft)
            b64 = base64.b64encode(pdf_buffer.read()).decode()
            href = f'<a href="data:application/pdf;base64,{b64}" download="resume_analysis_report.pdf">📄 Click here to download your PDF report</a>'
            st.markdown(href, unsafe_allow_html=True)
