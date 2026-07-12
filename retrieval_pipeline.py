from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings


persistent_directory = "db/chroma_db"

embedding_model = OllamaEmbeddings(model="nomic-embed-text")

db = Chroma(
    persist_directory=persistent_directory,
    embedding_function=embedding_model,
    collection_metadata={"hnsw:space":"cosine"}
)

query = "which island does SpaceX lease for its launches in the Pacific?"

retriever = db.as_retriever(search_kwargs={"k":3})


relevant_docs = retriever.invoke(query)

