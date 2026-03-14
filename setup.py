"""
Setup script for Exam Predictor
Handles installation and initialization
"""

import os
import sys
import subprocess
import shutil
from pathlib import Path


def print_header(text):
    """Print formatted header"""
    print("\n" + "=" * 60)
    print(f"  {text}")
    print("=" * 60)


def print_step(step_num, text):
    """Print step message"""
    print(f"\n[Step {step_num}] {text}...")


def check_python_version():
    """Check Python version"""
    print_step(1, "Checking Python version")
    
    version = sys.version_info
    required_version = (3, 8)
    
    if version >= required_version:
        print(f"✅ Python {version.major}.{version.minor}.{version.micro} (OK)")
        return True
    else:
        print(f"❌ Python {required_version[0]}.{required_version[1]}+ required")
        print(f"   Current: {version.major}.{version.minor}.{version.micro}")
        return False


def create_venv():
    """Create virtual environment"""
    print_step(2, "Creating virtual environment")
    
    venv_path = "venv"
    
    if os.path.exists(venv_path):
        print(f"⚠️  Virtual environment already exists at {venv_path}")
        response = input("Delete and recreate? (y/n): ")
        if response.lower() == 'y':
            shutil.rmtree(venv_path)
            subprocess.run([sys.executable, "-m", "venv", venv_path], check=True)
            print(f"✅ Virtual environment created at {venv_path}")
        else:
            print(f"✅ Using existing virtual environment")
    else:
        subprocess.run([sys.executable, "-m", "venv", venv_path], check=True)
        print(f"✅ Virtual environment created at {venv_path}")


def get_pip_path():
    """Get pip executable path based on OS"""
    if sys.platform == "win32":
        return os.path.join("venv", "Scripts", "pip.exe")
    else:
        return os.path.join("venv", "bin", "pip")


def install_requirements():
    """Install required packages"""
    print_step(3, "Installing required packages")
    
    pip_path = get_pip_path()
    
    if not os.path.exists(pip_path):
        print("❌ pip not found. Virtual environment may not be created properly.")
        return False
    
    try:
        # Upgrade pip first
        print("  Upgrading pip...")
        subprocess.run([pip_path, "install", "--upgrade", "pip"], 
                      capture_output=True, check=True)
        
        # Install requirements
        print("  Installing packages from requirements.txt...")
        subprocess.run([pip_path, "install", "-r", "requirements.txt"], 
                      check=True)
        
        print("✅ All packages installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing packages: {str(e)}")
        return False


def check_tesseract():
    """Check if Tesseract OCR is installed"""
    print_step(4, "Checking Tesseract OCR")
    
    tesseract_paths = [
        r"C:\Program Files\Tesseract-OCR\tesseract.exe",
        r"C:\Program Files (x86)\Tesseract-OCR\tesseract.exe",
    ]
    
    found = False
    for path in tesseract_paths:
        if os.path.exists(path):
            print(f"✅ Tesseract found at: {path}")
            found = True
            break
    
    if not found:
        print("⚠️  Tesseract OCR not found")
        print("\nTo enable image-to-text OCR:")
        print("1. Download: https://github.com/UB-Mannheim/tesseract/wiki")
        print("2. Install with default path or update path in config.py")
        print("3. Re-run this script to verify installation")
        response = input("\nContinue without Tesseract? (y/n): ")
        return response.lower() == 'y'
    
    return True


def create_directories():
    """Create necessary directories"""
    print_step(5, "Creating directories")
    
    directories = ["uploads", "outputs", "logs"]
    
    for dir_name in directories:
        os.makedirs(dir_name, exist_ok=True)
        print(f"✅ Directory created/verified: {dir_name}/")


def test_imports():
    """Test if all imports work"""
    print_step(6, "Testing imports")
    
    try:
        import streamlit
        print("✅ streamlit")
        
        import pytesseract
        print("✅ pytesseract")
        
        import PIL
        print("✅ PIL")
        
        import PyPDF2
        print("✅ PyPDF2")
        
        from sklearn.feature_extraction.text import TfidfVectorizer
        print("✅ scikit-learn")
        
        import nltk
        print("✅ nltk")
        
        import plotly
        print("✅ plotly")
        
        import fastapi
        print("✅ fastapi")
        
        print("\n✅ All imports successful!")
        return True
    except ImportError as e:
        print(f"❌ Import error: {str(e)}")
        return False


def download_nltk_data():
    """Download required NLTK data"""
    print_step(7, "Downloading NLTK data")
    
    try:
        import nltk
        download_packages = ["stopwords", "punkt", "wordnet"]
        
        for package in download_packages:
            print(f"  Downloading {package}...")
            nltk.download(package, quiet=True)
        
        print("✅ NLTK data downloaded")
        return True
    except Exception as e:
        print(f"⚠️  Warning: {str(e)}")
        print("   This is non-critical, app can still run")
        return True


def display_final_instructions():
    """Display final setup instructions"""
    print_header("✅ SETUP COMPLETE!")
    
    print("\n📚 PROJECT STRUCTURE:")
    print("""
exam_predictor/
├── app.py              # Main Streamlit frontend
├── backend.py          # FastAPI backend (optional)
├── question_generator.py  # Question generation engine
├── analyzer.py         # Text analysis
├── ocr.py             # OCR utilities
├── planner.py         # Study plan generation
├── config.py          # Configuration settings
├── requirements.txt   # Python dependencies
├── venv/              # Virtual environment
├── uploads/           # Upload folder
└── outputs/           # Output folder
    """)
    
    print("\n🚀 NEXT STEPS:")
    print("\n1. Activate virtual environment:")
    if sys.platform == "win32":
        print("   venv\\Scripts\\activate")
    else:
        print("   source venv/bin/activate")
    
    print("\n2. Run the Streamlit app:")
    print("   streamlit run app.py")
    
    print("\n3. (Optional) Run test script:")
    print("   python test_generator.py")
    
    print("\n4. (Optional) Start FastAPI backend:")
    print("   python backend.py")
    
    print("\n📖 DOCUMENTATION:")
    print("   - README.md: Full documentation")
    print("   - QUICKSTART.md: Quick start guide")
    print("   - config.py: Customizable settings")
    
    print("\n💡 TIPS:")
    print("   - Upload 3-5 past exam papers for best results")
    print("   - Use clear, scanned PDFs for better text extraction")
    print("   - Customize templates in question_generator.py")
    
    print("\n✨ You're all set! Happy learning!")
    print("\n")


def main():
    """Run complete setup"""
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    
    print_header("EXAM PREDICTOR SETUP")
    
    try:
        # Check prerequisites
        if not check_python_version():
            print("\n❌ Setup failed: Python version not supported")
            sys.exit(1)
        
        # Create virtual environment
        create_venv()
        
        # Install packages
        if not install_requirements():
            print("\n⚠️  Some packages failed to install")
            response = input("Continue anyway? (y/n): ")
            if response.lower() != 'y':
                sys.exit(1)
        
        # Check Tesseract
        if not check_tesseract():
            print("\n⚠️  Setup continuing without Tesseract")
        
        # Create directories
        create_directories()
        
        # Test imports
        if not test_imports():
            print("\n⚠️  Some imports failed, but setup can continue")
        
        # Download NLTK data
        download_nltk_data()
        
        # Display instructions
        display_final_instructions()
        
    except KeyboardInterrupt:
        print("\n\n😢 Setup cancelled by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n\n❌ Setup failed with error: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
