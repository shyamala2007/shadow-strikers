import os
import subprocess
import sys

def main():
    print("Starting DocuMind AI Backend...")
    
    # Check for virtual environment
    if not os.path.exists("venv"):
        print("Creating virtual environment...")
        subprocess.run([sys.executable, "-m", "venv", "venv"])
        print("Installing dependencies...")
        subprocess.run(["venv\\Scripts\\pip", "install", "-r", "requirements.txt"])
    
    # Run the server
    print("Launching FastAPI server on http://localhost:8000")
    subprocess.run(["venv\\Scripts\\python", "main.py"])

if __name__ == "__main__":
    main()
