#!/usr/bin/env python3
"""
Quick start script — runs the backend without Docker.
Usage: python run.py
"""
import subprocess
import sys
import os

def main():
    print("🚀 Starting AI Algorithm Visualization Backend\n")

    # Check for .env
    if not os.path.exists(".env"):
        if os.path.exists(".env.example"):
            print("⚠️  No .env file found. Copy .env.example and add your OPENAI_API_KEY:\n")
            print("    cp .env.example .env\n")
        else:
            print("⚠️  Create a .env file with OPENAI_API_KEY=your-key\n")

    # Install deps
    print("📦 Installing dependencies...")
    subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt", "-q"])

    print("\n✅ Starting server on http://localhost:8000")
    print("   WebSocket: ws://localhost:8000/ws/visualize")
    print("   API docs:  http://localhost:8000/docs\n")

    os.execvp("uvicorn", ["uvicorn", "main:app", "--reload", "--port", "8000"])

if __name__ == "__main__":
    main()
