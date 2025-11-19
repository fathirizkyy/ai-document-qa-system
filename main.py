from models.embeddings import create_embeddings
from models.llm import create_llm
from models.loader import load_documents
from models.pipeline import rag_pipeline
from models.prompt import create_prompt
from models.splitter import split_documents
from models.vectorstore import create_vectorstore


if __name__ == "__main__":
    document=load_documents()
    chunk=split_documents(document)
    embeddings=create_embeddings()
    vectorstore, retriever = create_vectorstore(chunk, embeddings)
    llm = create_llm()
    prompt=create_prompt()
    query = "Apa saja proyek AI yang dilakukan tahun 2024?"
    answer, docs =rag_pipeline(query, retriever, prompt, llm)
    print("🧠 Jawaban Model:\n")
    print(answer.content.strip())

    print("\n📄 Dokumen Sumber:")
    for i, d in enumerate(docs, 1):
        print(f"{i}. {d.metadata.get('source', 'Tidak diketahui')}")