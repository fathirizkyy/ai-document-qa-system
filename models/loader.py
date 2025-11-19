import os
from langchain_community.document_loaders import PyPDFLoader, DirectoryLoader
def load_documents():
    """Membaca semua file PDF di folder data/."""
    base_dir = os.path.dirname(os.path.abspath(__file__))  # lokasi file loader.py
    data_path = os.path.join(base_dir, "../data") 

    loader = DirectoryLoader(
        path=data_path,
        glob="**/*.pdf",
        loader_cls=PyPDFLoader,
    )
    documents = loader.load()
    return documents