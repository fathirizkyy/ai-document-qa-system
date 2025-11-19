from langchain_huggingface import HuggingFaceEmbeddings

def create_embeddings():
    """Membuat model embedding menggunakan HuggingFace."""
    model_name = "all-MiniLM-L6-v2"
    embeddings = HuggingFaceEmbeddings(model_name=model_name)
    return embeddings
