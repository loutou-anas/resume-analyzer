from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

# Load local model (only once)
model = SentenceTransformer("all-MiniLM-L6-v2")

def get_embedding(text):
    return model.encode(text)

def calculate_similarity(resume_text, jd_text):
    resume_emb = np.array(get_embedding(resume_text)).reshape(1, -1)
    jd_emb = np.array(get_embedding(jd_text)).reshape(1, -1)

    similarity = cosine_similarity(resume_emb, jd_emb)[0][0]
    return round(similarity * 100, 2)
