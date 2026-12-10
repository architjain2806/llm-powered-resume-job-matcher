
import faiss
import numpy as np

from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


# Load pretrained Sentence Transformer model
model = SentenceTransformer("all-MiniLM-L6-v2")


# ---------------------------------------
# FUNCTION 1: Semantic Similarity
# ---------------------------------------

def calculate_similarity(resume_text, job_description):

    if not resume_text.strip() or not job_description.strip():
        return 0.0

    embeddings = model.encode([
        resume_text,
        job_description
    ])

    similarity = cosine_similarity(
        [embeddings[0]],
        [embeddings[1]]
    )

    score = similarity[0][0] * 100

    return round(float(score), 2)


# ---------------------------------------
# FUNCTION 2: FAISS Skill Matching
# ---------------------------------------

def find_matching_skills(
    resume_skills,
    job_skills,
    threshold=0.55
):

    # Handle empty skill lists
    if not resume_skills or not job_skills:
        return []

    # Convert skills into embeddings
    resume_vectors = model.encode(
        resume_skills,
        convert_to_numpy=True
    )

    job_vectors = model.encode(
        job_skills,
        convert_to_numpy=True
    )

    # Convert vectors into float32
    resume_vectors = np.ascontiguousarray(
        resume_vectors.astype("float32")
    )

    job_vectors = np.ascontiguousarray(
        job_vectors.astype("float32")
    )

    # Normalize embeddings
    faiss.normalize_L2(resume_vectors)
    faiss.normalize_L2(job_vectors)

    # Create FAISS index
    index = faiss.IndexFlatIP(
        resume_vectors.shape[1]
    )

    # Add resume skill embeddings
    index.add(resume_vectors)

    # Find closest resume skill for each job skill
    scores, indices = index.search(
        job_vectors,
        1
    )

    results = []

    # Process matching results
    for i, idx in enumerate(indices):

        similarity = float(scores[i][0])

        if idx[0] != -1 and similarity >= threshold:

            results.append({
                "job_skill": job_skills[i],
                "resume_skill": resume_skills[idx[0]],
                "similarity": round(similarity, 3),
                "matched": True
            })

        else:

            results.append({
                "job_skill": job_skills[i],
                "resume_skill": None,
                "similarity": round(similarity, 3),
                "matched": False
            })

    return results
