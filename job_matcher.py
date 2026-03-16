from langchain_openai import OpenAIEmbeddings
from sklearn.metrics.pairwise import cosine_similarity

embeddings= OpenAIEmbeddings()

def compute_match(resume_text, job_description):

    resume_vector= embeddings.embed_query(resume_text)
    job_vector= embeddings.embed_query(job_description)

    score= cosine_similarity(
        [resume_vector],
        [job_vector]
    )[0][0]

    return score

