from langchain_core.prompts import ChatPromptTemplate

def create_prompt():
    """Template prompt untuk menjawab berdasarkan konteks dokumen."""
    template = """
Gunakan konteks berikut untuk menjawab pertanyaan.
Jika jawabannya tidak ada, katakan "Saya tidak menemukan jawabannya."

Konteks:
{context}

Pertanyaan:
{question}
"""
    return ChatPromptTemplate.from_template(template)
