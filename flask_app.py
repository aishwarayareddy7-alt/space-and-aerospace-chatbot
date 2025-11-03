"""
Space & Aerospace AI Chatbot - Flask Backend API
Provides REST API endpoints for the HTML frontend.
"""

from flask import Flask, request, jsonify, render_template
import os
from rag_backend import SpaceAerospaceRAG
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize Flask app
app = Flask(__name__)

# Global RAG system instance
rag_system = None


@app.route('/')
def index():
    """Serve the main HTML page."""
    return render_template('index.html')


@app.route('/api/initialize', methods=['POST'])
def initialize_system():
    """
    Initialize the RAG system from documents.
    
    Request JSON:
        {
            "api_key": "your-openai-api-key",
            "docs_path": "./documents"
        }
    """
    global rag_system
    
    try:
        data = request.json
        api_key = data.get('api_key')
        docs_path = data.get('docs_path', './documents')
        
        # Set API key in environment
        if api_key:
            os.environ['OPENAI_API_KEY'] = api_key
        
        # Initialize RAG system
        rag_system = SpaceAerospaceRAG(docs_directory=docs_path)
        rag_system.initialize_from_documents()
        
        return jsonify({
            'success': True,
            'message': 'RAG system initialized successfully'
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/load_existing', methods=['POST'])
def load_existing():
    """
    Load RAG system from existing vector store.
    
    Request JSON:
        {
            "api_key": "your-openai-api-key",
            "docs_path": "./documents"
        }
    """
    global rag_system
    
    try:
        data = request.json
        api_key = data.get('api_key')
        docs_path = data.get('docs_path', './documents')
        
        # Set API key in environment
        if api_key:
            os.environ['OPENAI_API_KEY'] = api_key
        
        # Load existing vector store
        rag_system = SpaceAerospaceRAG(docs_directory=docs_path)
        rag_system.initialize_from_existing()
        
        return jsonify({
            'success': True,
            'message': 'Vector store loaded successfully'
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/ask', methods=['POST'])
def ask_question():
    """
    Ask a question to the RAG system.
    
    Request JSON:
        {
            "question": "What are ion thrusters?"
        }
    """
    global rag_system
    
    if rag_system is None:
        return jsonify({
            'success': False,
            'error': 'RAG system not initialized'
        }), 400
    
    try:
        data = request.json
        question = data.get('question')
        
        if not question:
            return jsonify({
                'success': False,
                'error': 'Question is required'
            }), 400
        
        # Get answer from RAG system
        result = rag_system.ask_question(question)
        
        # Format source documents
        sources = []
        for doc in result['source_documents']:
            sources.append({
                'content': doc.page_content[:300],
                'metadata': doc.metadata if hasattr(doc, 'metadata') else {}
            })
        
        return jsonify({
            'success': True,
            'question': result['question'],
            'answer': result['answer'],
            'sources': sources
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/status', methods=['GET'])
def get_status():
    """Get system status."""
    return jsonify({
        'initialized': rag_system is not None,
        'ready': rag_system is not None and rag_system.qa_chain is not None
    })


if __name__ == '__main__':
    # Run Flask app
    app.run(debug=True, host='0.0.0.0', port=5000)
