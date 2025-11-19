def rag_pipeline(query, retriever, prompt, llm):
    """Fungsi utama pipeline RAG."""
    docs = retriever.invoke(query)
    context = "\n\n".join(doc.page_content for doc in docs)
    formatted_prompt = prompt.format(context=context, question=query)
    answer = llm.invoke(formatted_prompt)
    return answer, docs
