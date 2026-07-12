import os
import shutil
import streamlit as st
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings

from ingestion_pipeline import load_documents, split_documents, create_vector_store

st.set_page_config(page_title="RAG System", layout="wide")
st.title("Local RAG System with Ollama")

# Sidebar for document upload
with st.sidebar:
    st.header("Document Upload")
    uploaded_files = st.file_uploader("Upload .txt or .pdf files", type=["txt", "pdf"], accept_multiple_files=True)
    clear_existing = st.checkbox("Clear existing database before processing")
    
    if st.button("Process Documents") and uploaded_files:
        with st.spinner("Saving and ingesting files..."):
            if clear_existing:
                if os.path.exists("db/chroma_db"):
                    try:
                        temp_embeddings = OllamaEmbeddings(model="nomic-embed-text")
                        temp_db = Chroma(persist_directory="db/chroma_db", embedding_function=temp_embeddings)
                        temp_db.delete_collection()
                        st.info("Existing database contents successfully wiped.")
                    except Exception:
                        pass
                if os.path.exists("docs"):
                    shutil.rmtree("docs")
                st.session_state.messages = []
                
            os.makedirs("docs", exist_ok=True)
            for file in uploaded_files:
                file_path = os.path.join("docs", file.name)
                with open(file_path, "wb") as f:
                    f.write(file.getbuffer())
            
            try:
                # Load all docs and re-create vector store
                docs = load_documents("docs")
                chunks = split_documents(docs)
                create_vector_store(chunks, "db/chroma_db")
                st.success("Documents processed and added to the knowledge base!")
            except Exception as e:
                st.error(f"Error during processing: {e}")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages from history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Accept user input
if prompt := st.chat_input("Ask a question about your documents:"):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    # Display user message in chat message container
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Display assistant response in chat message container
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                # Initialize Embeddings and Vector DB
                embeddings = OllamaEmbeddings(model="nomic-embed-text")
                vectorstore = Chroma(
                    persist_directory="db/chroma_db",
                    embedding_function=embeddings,
                    collection_metadata={"hnsw:space": "cosine"}
                )
                
                retriever = vectorstore.as_retriever(search_kwargs={"k": 2})
                
                # Get relevant chunks
                relevant_docs = retriever.invoke(prompt)
                
                if relevant_docs:
                    answer = "**Here are the most relevant chunks from your documents:**\n\n"
                    for i, doc in enumerate(relevant_docs):
                        source = doc.metadata.get('source', 'Unknown source')
                        answer += f"**Chunk {i+1}** (Source: `{source}`):\n```text\n{doc.page_content}\n```\n\n"
                else:
                    answer = "No relevant chunks found for your query."
                
                st.markdown(answer)
                st.session_state.messages.append({"role": "assistant", "content": answer})
            except Exception as e:
                st.error(f"Failed to generate response: {e}")
