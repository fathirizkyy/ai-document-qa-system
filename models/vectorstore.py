from langchain_chroma import Chroma

def create_vectorstore(chunks, embeddings):
    """Membuat dan menyimpan vectorstore ke folder chroma_db/."""
    persist_dir = "chroma_db"
    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=persist_dir
    )
    retriever = vectorstore.as_retriever(search_kwargs={"k": 5})
    return vectorstore, retriever
