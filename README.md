<div align="center">
  
  <h1>🤖 Local Streamlit RAG System</h1>
  <p><i>Chat with your personal documents locally using Streamlit, LangChain, and Ollama!</i></p>

  <p>
    <a href="https://streamlit.io/"><img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=Streamlit&logoColor=white" alt="Streamlit" /></a>
    <a href="https://ollama.com/"><img src="https://img.shields.io/badge/Ollama-Local_AI-black?style=flat-square&logo=ollama" alt="Ollama Local AI" /></a>
    <img src="https://img.shields.io/badge/LangChain-1C3C3C?style=flat-square&logo=langchain&logoColor=white" alt="LangChain" />
    <img src="https://img.shields.io/badge/ChromaDB-Vector_Store-orange?style=flat-square" alt="ChromaDB" />
  </p>

  <br />


  <img src="https://via.placeholder.com/800x400.png?text=Add+Project+Screenshot+Here" alt="Project Screenshot" width="800" style="border-radius: 8px; box-shadow: 0 4px 8px rgba(0,0,0,0.1);" />

  <br /><br />

<div align="center">
  <video src="" width="1000" controls muted poster="https://via.placeholder.com/1000x500.png?text=Add+Demo+Video+Here">
    Your browser does not support the video tag.
  </video>
</div>


</div>

<hr />

<h2>✨ Features</h2>
<ul>
  <li><strong>100% Local & Free:</strong> Uses <a href="https://ollama.com/">Ollama</a> for generating embeddings entirely on your machine. Zero API costs, absolute data privacy.</li>
  <li><strong>Seamless UI:</strong> Built with Streamlit for a clean, intuitive chat and file upload interface.</li>
  <li><strong>Multi-Format Support:</strong> Upload and query both `.txt` and `.pdf` files instantly.</li>
  <li><strong>Smart Retrieval:</strong> Leverages LangChain and ChromaDB to chunk, embed, and retrieve the most relevant sections of your documents.</li>
  <li><strong>Database Management:</strong> Easily clear and rebuild your knowledge base with a single click.</li>
</ul>

<hr />

<h2>🛠️ Prerequisites</h2>
<p>Before you begin, ensure you have the following installed on your machine:</p>
<ol>
  <li><strong>Ollama:</strong> Download and install it from <a href="https://ollama.com/download">ollama.com</a>.</li>
  <li><strong>Python 3.8+</strong></li>
</ol>

<hr />

<h2>🚀 Installation & Setup</h2>

<h3>1. Pull the Local Embedding Model</h3>
<p>Start Ollama and download the required embedding model (we are using <code>nomic-embed-text</code>):</p>
<pre><code>ollama pull nomic-embed-text</code></pre>
<p><i>Note: Ensure the Ollama server is running in the background.</i></p>

<h3>2. Install Dependencies</h3>
<p>Set up a virtual environment and install the required packages using the provided <code>requirements.txt</code>:</p>
<pre><code>python -m venv venv
source venv/bin/activate # On Windows use: venv\Scripts\activate

pip install -r requirements.txt</code></pre>

<hr />

<h2>💻 Usage</h2>
<p>Launch the Streamlit web application:</p>

<pre><code>streamlit run app.py</code></pre>

<p><strong>What happens next?</strong></p>
<ol>
  <li>A browser window will open automatically navigating to your local Streamlit app.</li>
  <li>Use the sidebar to upload your `.txt` or `.pdf` documents.</li>
  <li>Hit <strong>Process Documents</strong> to chunk, embed, and save them to ChromaDB.</li>
  <li>Type your queries into the chat interface to instantly retrieve the most relevant sections of your files!</li>
</ol>

<hr />

<h2>🤝 Contributing</h2>
<p>Pull requests are welcome! Feel free to open an issue or submit a PR to improve the UI, add support for more file types, or implement an LLM for generation.</p>

<div align="center">
  <p>Built with ☕, Python, and Local AI.</p>
</div>
