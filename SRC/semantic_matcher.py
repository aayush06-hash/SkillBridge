from functools import lru_cache
from sklearn.metrics.pairwise import cosine_similarity


@lru_cache(maxsize=1)
def load_model():
    from sentence_transformers import SentenceTransformer
    return SentenceTransformer("all-MiniLM-L6-v2")


def calculate_semantic_similarity(resume_text, internship_description):

    if not resume_text.strip() or not internship_description.strip():
        return 0.0

    model = load_model()

    embeddings = model.encode(
        [resume_text, internship_description],
        normalize_embeddings=True
    )

    similarity = cosine_similarity(
        [embeddings[0]],
        [embeddings[1]]
    )

    return round(float(similarity[0][0]) * 100, 2)