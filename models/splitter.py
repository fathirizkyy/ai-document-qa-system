from langchain_text_splitters import RecursiveCharacterTextSplitter

def split_documents(documents):
    """Memecah dokumen menjadi potongan teks (chunks)."""
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=2000,
        chunk_overlap=50,
        separators=["\n\n", "\n", ".", " "]
    )
    return splitter.split_documents(documents)
