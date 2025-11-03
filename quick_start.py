"""
Quick Start Script for Space & Aerospace AI Chatbot
This script helps you set up and run the chatbot quickly.
"""

import os
import sys
import subprocess

def print_banner():
    """Display welcome banner."""
    print("=" * 60)
    print("🚀 Space & Aerospace AI Chatbot - Quick Start")
    print("=" * 60)
    print()

def check_python_version():
    """Check if Python version is compatible."""
    print("Checking Python version...")
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ Python 3.8 or higher is required!")
        print(f"   Current version: {version.major}.{version.minor}.{version.micro}")
        return False
    print(f"✅ Python {version.major}.{version.minor}.{version.micro} detected")
    return True

def check_dependencies():
    """Check if dependencies are installed."""
    print("\nChecking dependencies...")
    try:
        import langchain
        import openai
        import streamlit
        import chromadb
        print("✅ All dependencies installed")
        return True
    except ImportError as e:
        print(f"❌ Missing dependencies: {e.name}")
        return False

def install_dependencies():
    """Install required dependencies."""
    print("\nInstalling dependencies...")
    print("This may take a few minutes...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError:
        print("❌ Failed to install dependencies")
        return False

def check_env_file():
    """Check if .env file exists."""
    print("\nChecking environment configuration...")
    if not os.path.exists(".env"):
        print("⚠️  .env file not found")
        print("   Creating from .env.example...")
        if os.path.exists(".env.example"):
            with open(".env.example", "r") as src:
                with open(".env", "w") as dst:
                    dst.write(src.read())
            print("✅ .env file created")
            print("   Please edit .env and add your OpenAI API key")
            return False
        else:
            print("❌ .env.example not found")
            return False
    
    # Check if API key is set
    with open(".env", "r") as f:
        content = f.read()
        if "your_openai_api_key_here" in content:
            print("⚠️  OpenAI API key not configured in .env")
            print("   Please edit .env and add your API key")
            return False
    
    print("✅ Environment configured")
    return True

def check_documents():
    """Check if documents directory exists and has files."""
    print("\nChecking documents...")
    if not os.path.exists("documents"):
        print("Creating documents directory...")
        os.makedirs("documents")
    
    # Count documents
    doc_count = 0
    if os.path.exists("documents"):
        for file in os.listdir("documents"):
            if file.endswith(('.pdf', '.txt')):
                doc_count += 1
    
    if doc_count > 0:
        print(f"✅ Found {doc_count} document(s)")
        return True
    else:
        print("⚠️  No documents found in ./documents")
        print("   Sample documents should be included")
        print("   You can add your own PDF or TXT files")
        return True

def run_streamlit():
    """Launch the Streamlit application."""
    print("\n" + "=" * 60)
    print("🚀 Launching Streamlit Application...")
    print("=" * 60)
    print("\nThe application will open in your browser.")
    print("If it doesn't, navigate to: http://localhost:8501")
    print("\nPress Ctrl+C to stop the application")
    print()
    
    try:
        subprocess.run([sys.executable, "-m", "streamlit", "run", "streamlit_app.py"])
    except KeyboardInterrupt:
        print("\n\nApplication stopped.")

def run_flask():
    """Launch the Flask application."""
    print("\n" + "=" * 60)
    print("🚀 Launching Flask Application...")
    print("=" * 60)
    print("\nNavigate to: http://localhost:5000")
    print("\nPress Ctrl+C to stop the application")
    print()
    
    try:
        subprocess.run([sys.executable, "flask_app.py"])
    except KeyboardInterrupt:
        print("\n\nApplication stopped.")

def main():
    """Main setup and run function."""
    print_banner()
    
    # Check Python version
    if not check_python_version():
        return
    
    # Check and install dependencies
    if not check_dependencies():
        install = input("\nInstall dependencies now? (y/n): ").lower()
        if install == 'y':
            if not install_dependencies():
                print("\nSetup failed. Please install dependencies manually:")
                print("pip install -r requirements.txt")
                return
        else:
            print("\nPlease install dependencies manually:")
            print("pip install -r requirements.txt")
            return
    
    # Check environment configuration
    env_ready = check_env_file()
    
    # Check documents
    check_documents()
    
    # If env not ready, don't launch
    if not env_ready:
        print("\n" + "=" * 60)
        print("⚠️  Setup incomplete!")
        print("=" * 60)
        print("\nNext steps:")
        print("1. Edit .env file and add your OpenAI API key")
        print("2. Run this script again")
        return
    
    # Choose interface
    print("\n" + "=" * 60)
    print("Choose Interface:")
    print("=" * 60)
    print("1. Streamlit (Recommended - Interactive UI)")
    print("2. Flask (HTML/CSS/JS)")
    print("3. Exit")
    
    choice = input("\nEnter choice (1-3): ").strip()
    
    if choice == "1":
        run_streamlit()
    elif choice == "2":
        run_flask()
    elif choice == "3":
        print("\nGoodbye! 👋")
    else:
        print("\nInvalid choice. Please run the script again.")

if __name__ == "__main__":
    main()
