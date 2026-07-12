import os
from langchain_community.document_loaders import TextLoader, DirectoryLoader, PyPDFLoader
from langchain_text_splitters import CharacterTextSplitter
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma
from dotenv import load_dotenv
import time
load_dotenv()

def load_documents(docs_path="docs"):
    # Load all the documents from the docs folder
    print("Loading documents from the docs folder....")

    if not os.path.exists(docs_path):
        raise FileNotFoundError(f"The directory {docs_path} does not exist. Please create it and add your company files")
    
    txt_loader = DirectoryLoader(
        path=docs_path,
        glob="*.txt",
        loader_cls=TextLoader
    )
    
    pdf_loader = DirectoryLoader(
        path=docs_path,
        glob="*.pdf",
        loader_cls=PyPDFLoader
    )

    documents = txt_loader.load() + pdf_loader.load()
    if(len(documents)==0):
        raise FileNotFoundError(f"No .txt or .pdf files in the folder indicated. Please add files to the directory")
    
    return documents

def split_documents(documents,chunk_size=800, chunk_overlap=0):
    # Split documents into smaller chunks with overlap
    print("Splitting documents into chunks...")

    text_splitter = CharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap
    )
    chunks = text_splitter.split_documents(documents)
    return chunks

def create_vector_store(chunks,persist_directory="db/chroma_db"):
    # Create and persist ChromaDb vector store
    print("Creating vector embeddings and storing them into ChromaDB....")

    batch_size = 50
    vectorstore = None

    embedding_model = OllamaEmbeddings(model="nomic-embed-text")

    print("--Creating vector store---")
# Initialize the vector store object once
    vectorstore = Chroma(
        persist_directory=persist_directory,
        embedding_function=embedding_model,
        collection_metadata={"hnsw:space": "cosine"}
    )
    
    # Process in smaller batches to prevent hanging/memory exhaustion
    batch_size = 20 
    for i in range(0, len(chunks), batch_size):
        batch = chunks[i : i + batch_size]
        print(f"Adding batch {i // batch_size + 1}/{(len(chunks) // batch_size) + 1}...")
        
        # Add the small batch to the store
        vectorstore.add_documents(batch)
        
        # Optional: slight delay to let Ollama/CPU breathe
        time.sleep(0.5)
        
    print(f"Finished. Saved to {persist_directory}")
    return vectorstore

def main():
    # Run document loading
    documents = load_documents(docs_path="docs")

    # chunking
    chunks = split_documents(documents)
    
    # create vector store
    vectorstore = create_vector_store(chunks,"db/chroma_db")

if __name__ == "__main__":
    main()