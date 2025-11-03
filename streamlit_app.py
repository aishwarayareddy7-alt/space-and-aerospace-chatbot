"""
Space and Aerospace Chatbot - Streamlit Frontend
Interactive web interface for querying aerospace knowledge using RAG.
"""

import streamlit as st
import os
from pathlib import Path
from rag_backend import SpaceAerospaceRAG

# Page configuration
st.set_page_config(
    page_title="Space and Aerospace Chatbot",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better UI
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        color: #1f77b4;
        text-align: center;
        padding: 1rem 0;
    }
    .chat-message {
        padding: 1rem;
        border-radius: 0.5rem;
        margin-bottom: 1rem;
    }
    .user-message {
        background-color: #e3f2fd;
    }
    .bot-message {
        background-color: #f5f5f5;
    }
    .source-doc {
        background-color: #fff3cd;
        padding: 0.5rem;
        border-radius: 0.3rem;
        margin-top: 0.5rem;
        font-size: 0.9rem;
    }
    </style>
""", unsafe_allow_html=True)


def initialize_session_state():
    """Initialize Streamlit session state variables."""
    if 'rag_system' not in st.session_state:
        st.session_state.rag_system = None
    if 'chat_history' not in st.session_state:
        st.session_state.chat_history = []
    if 'initialized' not in st.session_state:
        st.session_state.initialized = False
    if 'documents_path' not in st.session_state:
        st.session_state.documents_path = "./documents"


def setup_sidebar():
    """Setup sidebar with configuration and document upload."""
    with st.sidebar:
        st.header("⚙️ Configuration")
        
        st.divider()
        
        # Document management section
        st.header("📚 Document Management")
        
        # Documents directory
        docs_path = st.text_input(
            "Documents Directory",
            value=st.session_state.documents_path,
            help="Path to directory containing aerospace documents"
        )
        st.session_state.documents_path = docs_path
        
        # Create documents directory if it doesn't exist
        if not os.path.exists(docs_path):
            if st.button("Create Documents Directory"):
                os.makedirs(docs_path, exist_ok=True)
                st.success(f"Created directory: {docs_path}")
        
        # File uploader
        uploaded_files = st.file_uploader(
            "Upload Aerospace Documents",
            type=['pdf', 'txt'],
            accept_multiple_files=True,
            help="Upload PDF or TXT files about space and aerospace"
        )
        
        # Save uploaded files
        if uploaded_files:
            os.makedirs(docs_path, exist_ok=True)
            for uploaded_file in uploaded_files:
                file_path = os.path.join(docs_path, uploaded_file.name)
                with open(file_path, "wb") as f:
                    f.write(uploaded_file.getbuffer())
            st.success(f"Uploaded {len(uploaded_files)} file(s)")
        
        st.divider()
        
        # System initialization
        st.header("🚀 System Control")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Initialize from documents button
            if st.button("Initialize System", use_container_width=True):
                initialize_rag_system(docs_path)
        
        with col2:
            # Load from existing vector store
            if st.button("Load Existing DB", use_container_width=True):
                if not os.getenv("OPENAI_API_KEY"):
                    st.info("💡 Running in fallback mode (no OpenAI API key)")
                load_existing_vector_store(docs_path)
        
        # Clear chat history
        if st.button("Clear Chat History", use_container_width=True):
            st.session_state.chat_history = []
            st.rerun()
        
        # System status
        st.divider()
        st.header("📊 Status")
        if st.session_state.initialized:
            st.success("✅ System Ready")
        else:
            st.warning("⚠️ System Not Initialized")
        
        # Display document count
        if os.path.exists(docs_path):
            pdf_count = len(list(Path(docs_path).glob("**/*.pdf")))
            txt_count = len(list(Path(docs_path).glob("**/*.txt")))
            st.info(f"📄 Documents: {pdf_count} PDFs, {txt_count} TXTs")


def initialize_rag_system(docs_path: str):
    """Initialize RAG system from documents."""
    with st.spinner("Initializing RAG system... This may take a few minutes."):
        try:
            rag = SpaceAerospaceRAG(docs_directory=docs_path)
            if not os.getenv("OPENAI_API_KEY"):
                st.info("Running in fallback mode: no OpenAI API key detected. Answers will show relevant excerpts from your documents.")
            rag.initialize_from_documents()
            st.session_state.rag_system = rag
            st.session_state.initialized = True
            st.success("✅ RAG system initialized successfully!")
            st.rerun()
        except Exception as e:
            st.error(f"Error initializing system: {str(e)}")
            st.session_state.initialized = False


def load_existing_vector_store(docs_path: str):
    """Load RAG system from existing vector store."""
    with st.spinner("Loading existing vector database..."):
        try:
            # Create RAG instance
            rag = SpaceAerospaceRAG(docs_directory=docs_path)
            
            # Load from existing store
            rag.initialize_from_existing()
            
            # Store in session state
            st.session_state.rag_system = rag
            st.session_state.initialized = True
            
            st.success("✅ Vector database loaded successfully!")
            st.rerun()
            
        except Exception as e:
            st.error(f"Error loading vector store: {str(e)}")
            st.session_state.initialized = False


def display_chat_history():
    """Display chat history with styled messages."""
    for i, chat in enumerate(st.session_state.chat_history):
        # User question
        st.markdown(
            f'<div class="chat-message user-message"><b>🧑 You:</b> {chat["question"]}</div>',
            unsafe_allow_html=True
        )
        
        # Bot answer
        st.markdown(
            f'<div class="chat-message bot-message"><b>🤖 Assistant:</b> {chat["answer"]}</div>',
            unsafe_allow_html=True
        )
        
        # Source documents (expandable)
        if chat.get("sources"):
            with st.expander(f"📖 View Sources ({len(chat['sources'])} documents)"):
                for j, source in enumerate(chat["sources"]):
                    st.markdown(f"**Source {j+1}:**")
                    st.text(source.page_content[:300] + "...")
                    if hasattr(source, 'metadata'):
                        st.caption(f"From: {source.metadata.get('source', 'Unknown')}")
                    st.divider()


def main():
    """Main application function."""
    # Initialize session state
    initialize_session_state()
    
    # Setup sidebar
    setup_sidebar()
    
    # Main content area
    st.markdown('<h1 class="main-header">🚀 Space and Aerospace Chatbot</h1>', unsafe_allow_html=True)
    st.markdown(
        """
        <div style='text-align: center; color: #666; margin-bottom: 2rem;'>
        Ask questions about space missions, rockets, satellites, and aerospace research!
        </div>
        """,
        unsafe_allow_html=True
    )
    
    # Check if system is initialized
    if not st.session_state.initialized:
        st.info("👈 Please initialize the system using the sidebar controls")
        
        # Quick start guide
        with st.expander("📖 Quick Start Guide"):
            st.markdown("""
            ### Getting Started:
            1. **Upload Documents** (PDF or TXT files about space/aerospace)
            2. **Click 'Initialize System'** to process documents
            3. **Start Asking Questions!**
            
            ### Example Questions:
            - What are the main types of rocket propulsion systems?
            - Explain how satellites maintain their orbits
            - What is the difference between LEO and GEO orbits?
            - How does the James Webb Space Telescope work?
            """)
        return
    
    # Display chat history
    display_chat_history()
    
    # Chat input
    st.divider()
    
    # Question input form
    with st.form(key="question_form", clear_on_submit=True):
        col1, col2 = st.columns([5, 1])
        
        with col1:
            user_question = st.text_input(
                "Ask a question about space and aerospace:",
                placeholder="e.g., How do ion thrusters work?",
                label_visibility="collapsed"
            )
        
        with col2:
            submit_button = st.form_submit_button("Ask 🚀", use_container_width=True)
    
    # Process question
    if submit_button and user_question:
        if st.session_state.rag_system is None:
            st.error("Please initialize the RAG system first")
        else:
            with st.spinner("Thinking... 🤔"):
                try:
                    # Get answer from RAG system
                    result = st.session_state.rag_system.ask_question(user_question)
                    
                    # Add to chat history
                    st.session_state.chat_history.append({
                        "question": result["question"],
                        "answer": result["answer"],
                        "sources": result["source_documents"]
                    })
                    
                    # Rerun to display new message
                    st.rerun()
                    
                except Exception as e:
                    st.error(f"Error processing question: {str(e)}")
    
    # Footer
    st.divider()
    st.markdown(
        """
        <div style='text-align: center; color: #888; font-size: 0.9rem;'>
        Space and Aerospace Chatbot | Powered by RAG & AI
        </div>
        """,
        unsafe_allow_html=True
    )


if __name__ == "__main__":
    main()
