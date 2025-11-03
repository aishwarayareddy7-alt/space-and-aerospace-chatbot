# Space & Aerospace AI Chatbot - Setup Guide

A RAG-based AI chatbot for answering questions about space missions, rockets, satellites, and aerospace research.

## 🚀 Features

- **RAG Architecture**: Retrieval-Augmented Generation using LangChain and OpenAI
- **Document Processing**: Supports PDF and TXT documents
- **Vector Database**: Efficient semantic search with ChromaDB
- **Dual Frontend**: Both Streamlit and HTML/Flask interfaces
- **Smart Retrieval**: Context-aware answers with source citations
- **Easy Setup**: Step-by-step installation guide

## 📋 Prerequisites

- Python 3.8 or higher
- OpenAI API Key ([Get one here](https://platform.openai.com/api-keys))
- 2GB+ free disk space
- Internet connection

## 🔧 Installation

### Step 1: Clone or Download the Project

Navigate to the project directory:
```bash
cd "c:\space and aerospace chatbot"
```

### Step 2: Create Virtual Environment (Recommended)

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- LangChain (RAG framework)
- OpenAI API client
- ChromaDB (vector database)
- Streamlit (web interface)
- Flask (API backend)
- Document processing libraries

### Step 4: Configure Environment

1. Copy the example environment file:
```bash
copy .env.example .env
```

2. Edit `.env` file and add your OpenAI API key:
```
OPENAI_API_KEY=sk-your-actual-api-key-here
```

3. (Optional) Adjust other settings:
```
OPENAI_MODEL=gpt-3.5-turbo
EMBEDDING_MODEL=text-embedding-ada-002
CHUNK_SIZE=1000
CHUNK_OVERLAP=200
TOP_K_RESULTS=3
```

### Step 5: Add Documents

Place your aerospace-related documents in the `documents/` folder:
- Supported formats: PDF, TXT
- Sample documents are already included:
  - `rocket_propulsion.txt`
  - `satellite_orbits.txt`
  - `space_missions.txt`

You can add your own documents about:
- Space missions
- Rocket technology
- Satellite systems
- Aerospace engineering
- Astronomy and astrophysics

## 🎯 Running the Application

### Option 1: Streamlit Interface (Recommended)

**Start the application:**
```bash
streamlit run streamlit_app.py
```

**Access the interface:**
- Browser will automatically open to `http://localhost:8501`
- Or manually navigate to the URL shown in terminal

**Using the Streamlit App:**
1. Enter your OpenAI API key in the sidebar
2. Upload additional documents (optional)
3. Click "Initialize System" to process documents
4. Start asking questions!

### Option 2: HTML/Flask Interface

**Start the Flask server:**
```bash
python flask_app.py
```

**Access the interface:**
- Open browser to `http://localhost:5000`

**Using the HTML Interface:**
1. Enter your OpenAI API key in the configuration panel
2. Click "Initialize System"
3. Wait for initialization to complete
4. Type your questions and click "Send 🚀"

## 📖 Usage Examples

### Example Questions

**Rocket Propulsion:**
- "What are the main types of rocket propulsion systems?"
- "How do ion thrusters work?"
- "Compare chemical and electric propulsion"
- "What is specific impulse?"

**Satellite Orbits:**
- "Explain the difference between LEO and GEO orbits"
- "How do satellites maintain their orbits?"
- "What is a sun-synchronous orbit?"
- "Where is the James Webb Space Telescope located?"

**Space Missions:**
- "Tell me about the Voyager missions"
- "What did Curiosity discover on Mars?"
- "When was the first human spaceflight?"
- "What is the Artemis program?"

### Python API Usage

You can also use the RAG backend directly in Python:

```python
from rag_backend import SpaceAerospaceRAG

# Initialize the RAG system
rag = SpaceAerospaceRAG(docs_directory="./documents")

# Process documents and create vector store
rag.initialize_from_documents()

# Ask questions
result = rag.ask_question("How do ion thrusters work?")

print(f"Answer: {result['answer']}")
print(f"Sources: {len(result['source_documents'])} documents")
```

**Load from existing vector store (faster):**
```python
# After first initialization
rag = SpaceAerospaceRAG(docs_directory="./documents")
rag.initialize_from_existing()

result = rag.ask_question("What is a Hohmann transfer orbit?")
```

## 🏗️ Architecture Overview

### RAG Pipeline

1. **Document Loading**: PDF/TXT files are loaded from the documents directory
2. **Text Splitting**: Documents are split into chunks (1000 chars with 200 char overlap)
3. **Embedding**: Chunks are converted to vector embeddings using OpenAI's API
4. **Vector Storage**: Embeddings stored in ChromaDB for efficient retrieval
5. **Query Processing**: User questions are embedded and matched with relevant chunks
6. **Answer Generation**: GPT generates answers using retrieved context

### Directory Structure

```
space and aerospace chatbot/
├── rag_backend.py          # Core RAG implementation
├── streamlit_app.py        # Streamlit web interface
├── flask_app.py            # Flask API backend
├── requirements.txt        # Python dependencies
├── .env                    # Environment configuration
├── documents/              # Your aerospace documents
│   ├── rocket_propulsion.txt
│   ├── satellite_orbits.txt
│   └── space_missions.txt
├── vector_db/              # Generated vector database
├── templates/              # HTML templates
│   └── index.html
└── static/                 # CSS and JavaScript
    ├── style.css
    └── script.js
```

## ⚙️ Configuration Options

### Model Selection

Change the OpenAI model in `.env`:
```
# For better quality (higher cost)
OPENAI_MODEL=gpt-4

# For faster responses (lower cost)
OPENAI_MODEL=gpt-3.5-turbo
```

### Retrieval Settings

Adjust how many documents are retrieved:
```
TOP_K_RESULTS=5  # Retrieve top 5 most relevant chunks
```

### Chunk Size

Modify text splitting parameters:
```
CHUNK_SIZE=1500      # Larger chunks = more context
CHUNK_OVERLAP=300    # More overlap = better coherence
```

## 🐛 Troubleshooting

### "OPENAI_API_KEY not found"
- Make sure `.env` file exists in project root
- Verify API key is correctly set in `.env`
- Check that `.env` is loaded (restart application)

### "No documents loaded"
- Verify documents exist in `./documents` folder
- Check file formats (must be .pdf or .txt)
- Ensure files are not corrupted

### "ImportError: No module named..."
- Activate virtual environment
- Run `pip install -r requirements.txt` again
- Check Python version (3.8+ required)

### Slow initialization
- First-time setup processes all documents (normal)
- Subsequent runs can use "Load Existing DB" (much faster)
- Reduce CHUNK_SIZE for faster processing

### Poor answer quality
- Increase TOP_K_RESULTS to retrieve more context
- Use gpt-4 instead of gpt-3.5-turbo
- Add more relevant documents
- Increase CHUNK_SIZE for more context per chunk

## 💡 Tips for Best Results

1. **Quality Documents**: Use well-written, technical documents for better answers
2. **Specific Questions**: More specific questions get better answers
3. **Source Review**: Check source documents to verify answer accuracy
4. **Incremental Updates**: Add documents gradually and test
5. **Vector DB Management**: Delete `vector_db/` folder to rebuild from scratch

## 🔒 Security Notes

- **Never commit** `.env` file to version control
- Keep your OpenAI API key secure
- Monitor API usage to avoid unexpected costs
- Use environment variables for production deployments

## 📊 Cost Estimates

OpenAI API usage costs (approximate):

**Initialization (one-time per document set):**
- 100 pages of text: ~$0.10-0.50
- Embeddings stored locally (no recurring cost)

**Queries:**
- GPT-3.5-turbo: ~$0.002 per question
- GPT-4: ~$0.03 per question

**Tips to reduce costs:**
- Use existing vector store (avoid re-initialization)
- Use gpt-3.5-turbo for development
- Limit TOP_K_RESULTS to reduce token usage

## 🚀 Advanced Usage

### Custom Prompts

Modify the prompt in `rag_backend.py`:
```python
prompt_template = """Your custom prompt here..."""
```

### Add New Document Types

Extend document loaders in `rag_backend.py`:
```python
# Add support for DOCX
from langchain_community.document_loaders import Docx2txtLoader

if file_path.endswith('.docx'):
    loader = Docx2txtLoader(file_path)
```

### Multiple Vector Stores

Create separate instances for different domains:
```python
rockets_rag = SpaceAerospaceRAG(
    docs_directory="./docs/rockets",
    vector_db_path="./vector_db_rockets"
)

satellites_rag = SpaceAerospaceRAG(
    docs_directory="./docs/satellites",
    vector_db_path="./vector_db_satellites"
)
```

## 📚 Additional Resources

- [LangChain Documentation](https://python.langchain.com/)
- [OpenAI API Reference](https://platform.openai.com/docs)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [ChromaDB Documentation](https://docs.trychroma.com/)

## 🤝 Contributing

To add features or improvements:
1. Add new documents to enhance knowledge base
2. Extend frontend with additional features
3. Optimize retrieval parameters
4. Add support for more document types

## 📄 License

This project is provided as-is for educational and research purposes.

## 🙏 Acknowledgments

- OpenAI for GPT and embedding models
- LangChain for RAG framework
- ChromaDB for vector storage
- Streamlit for rapid web development

---

**Need Help?** Check the troubleshooting section or review the example code in each module.

**Ready to explore space? Start asking questions! 🚀**
