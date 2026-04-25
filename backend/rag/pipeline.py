from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS 

def create_db(texts): 
    # Use a standard sentene-transformers model for embeddings
    model_name = "sentence-transformers/all-MiniLM-L6-v2"
    embeddings = HuggingFaceEmbeddings(model_name=model_name)
    return FAISS.from_texts(texts, embeddings) 

def search(db, q): 
    return [d.page_content for d in db.similarity_search(q)] 
