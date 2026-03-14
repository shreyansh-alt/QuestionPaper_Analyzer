# 📊 Exam Predictor - AI Question Paper Analyzer & Generator

A comprehensive application that analyzes past exam papers, predicts important topics, and generates practice questions using AI.

## 🌟 Features

### 1. **📈 Analyze Question Papers**
- Upload PDF or Image files of past exam papers
- Extract text using OCR (for images) or PDF parsing
- Use TF-IDF analysis to identify important topics
- Get study recommendations based on topic importance
- View detailed visualizations and statistics

### 2. **❓ Generate Practice Questions**
- Create custom practice questions based on detected topics
- Choose question types:
  - Multiple Choice
  - Short Answer
  - Essay Questions
- Set difficulty levels: Easy, Medium, Hard, or Mixed
- Generate sample answers for each question
- Download questions as JSON

### 3. **📝 Generate Complete Question Papers**
- Create full exam papers with custom structure
- Set total marks and question distribution
- Organize questions by difficulty
- Include multiple question types
- View difficulty distribution charts
- Download complete papers with metadata

### 4. **🔧 FastAPI Backend** (Optional)
- RESTful API for programmatic access
- Analyze documents via `/analyze` endpoint
- Generate questions via `/generate_questions` endpoint
- Create question papers via `/generate_paper` endpoint
- CORS enabled for cross-origin requests

## 📦 Installation

1. **Clone or extract the project:**
```bash
cd exam_predictor
```

2. **Create and activate virtual environment:**
```bash
python -m venv venv
venv\Scripts\activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

4. **Install Tesseract OCR** (for image processing):
   - Download from: https://github.com/UB-Mannheim/tesseract/wiki
   - Install to: `C:\Program Files\Tesseract-OCR`
   - Or update path in `app.py` line 22

## 🚀 Usage

### Frontend (Streamlit)

1. **Start the application:**
```bash
streamlit run app.py
```

2. **Use the application:**
   - Select a mode from the sidebar (Analyze Papers, Generate Questions, or Generate Paper)
   - Follow the on-screen instructions
   - Upload files or enter topics
   - View results and download outputs

### Backend (FastAPI - Optional)

1. **Start the API server:**
```bash
python backend.py
```

2. **Access the API:**
   - Swagger UI: http://localhost:8000/docs
   - ReDoc: http://localhost:8000/redoc

3. **Example API calls:**

**Analyze Documents:**
```bash
curl -X POST "http://localhost:8000/analyze" \
  -F "files=@exam1.pdf" \
  -F "files=@exam2.pdf"
```

**Generate Questions:**
```bash
curl -X POST "http://localhost:8000/generate_questions" \
  -H "Content-Type: application/json" \
  -d '{
    "topics": ["Algebra", "Calculus"],
    "num_questions": 10,
    "question_types": ["multiple_choice", "short_answer"],
    "difficulty": "mixed"
  }'
```

**Generate Question Paper:**
```bash
curl -X POST "http://localhost:8000/generate_paper" \
  -H "Content-Type: application/json" \
  -d '{
    "topics": ["Algebra", "Calculus", "Probability"],
    "total_marks": 100,
    "question_distribution": {
      "multiple_choice": 0.2,
      "short_answer": 0.5,
      "essay": 0.3
    }
  }'
```

## 📁 Project Structure

```
exam_predictor/
├── app.py                 # Main Streamlit Frontend
├── backend.py            # FastAPI Backend (Optional)
├── question_generator.py # Question Generation Engine
├── analyzer.py           # Text Analysis Utilities
├── ocr.py               # OCR Text Extraction
├── planner.py           # Study Plan Generation
├── requirements.txt     # Python Dependencies
└── README.md            # This file
```

## 🔧 Components

### `app.py` - Streamlit Frontend
- Multi-mode interface with sidebar navigation
- Document upload and analysis
- Interactive visualizations
- Question generation interface
- Question paper creation
- Download functionality

### `backend.py` - FastAPI Server
- RESTful API endpoints
- Document processing
- Question generation
- Paper creation
- CORS support

### `question_generator.py` - Question Generation Engine
**Key Classes:**
- `QuestionGenerator`: Main class for question generation
  - `generate_questions()`: Generate individual questions
  - `generate_question_paper()`: Create complete papers
  - Template-based question creation
  - Difficulty-based marking system

### `analyzer.py` - Text Analysis
- Topic extraction
- Frequency analysis
- Subject categorization

### `planner.py` - Study Planning
- Generate study recommendations
- Prioritize topics by importance
- Create study schedules

## 📊 Question Types

### Multiple Choice
- Automatically generated options
- Correct answer + 3 distractors
- Marks: 1-2 based on difficulty

### Short Answer
- 2-3 sentence responses
- Definition-based questions
- Marks: 2-4 based on difficulty

### Essay Questions
- Comprehensive topic coverage
- Analysis and evaluation focus
- Marks: 5-10 based on difficulty

### True/False
- Quick assessment questions
- Statement-based format
- Marks: 0.5-1 based on difficulty

## 🎯 Difficulty Levels

- **Easy**: Basic concepts, definitions, fundamental principles
- **Medium**: Applications, explanations, comparisons
- **Hard**: Analysis, evaluations, comprehensive synthesis

## 📥 Input Formats

- **Documents**: PDF files, PNG, JPG, JPEG images
- **Topics**: Comma-separated or manually selected
- **Marks**: 25 to 200 (for question papers)

## 📤 Output Formats

- **JSON**: Questions with metadata, complete papers
- **CSV**: Topic analysis (via dataframe)
- **Interactive UI**: Charts, tables, expandable sections

## ⚙️ Configuration

### Tesseract OCR Path
Edit line 22 in `app.py`:
```python
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
```

### Question Generation Parameters
Edit `question_generator.py`:
- `QUESTION_TEMPLATES`: Customize question templates
- `SAMPLE_ANSWERS`: Modify answer examples
- `DIFFICULTY_LEVELS`: Adjust difficulty distribution

### Frontend Theme
Streamlit theme settings in `app.py` sidebar

## 🐛 Troubleshooting

### Tesseract Not Found
- Ensure Tesseract-OCR is installed
- Update the path in `app.py`
- Test: `pytesseract.pytesseract.pytesseract_cmd`

### PDF Extraction Issues
- Some PDFs may be scanned images - use OCR mode
- Try re-saving PDF in a different format

### No Topics Found
- Upload files with minimum 5 meaningful words
- Ensure documents are in English
- Try removing very small files

### API Connection Errors
- Ensure backend is running: `python backend.py`
- Check if port 8000 is available
- Verify CORS settings in `backend.py`

## 📋 Sample Workflow

1. **Analyze Past Papers**
   - Upload 3-5 past exam papers
   - View identified topics and importance scores
   - Review study recommendations

2. **Generate Practice Questions**
   - Select top 5 topics from analysis
   - Generate 20 mixed difficulty questions
   - Download for offline study

3. **Create Full Paper**
   - Use all identified topics
   - Set total marks (e.g., 100)
   - Distribute: 20% MC, 50% Short Answer, 30% Essay
   - Download and print

## 🔒 Security Notes

- Local file processing only
- No data stored on external servers
- Tesseract runs locally
- API endpoints are not authenticated by default

## 🚀 Future Enhancements

- User authentication
- Database integration for question storage
- Advanced NLP for better question generation
- Machine learning for topic prediction
- Question difficulty calibration
- Answer evaluation with AI
- Export to multiple formats (PDF, Word)
- Question bank management
- Performance analytics

## 📞 Support

For issues or suggestions:
1. Check the troubleshooting section
2. Verify all dependencies are installed
3. Ensure Tesseract-OCR is properly configured
4. Review console error messages

## 📜 License

This project is open source and available for educational and commercial use.

## 🎓 Educational Purpose

This tool is designed to help:
- Students prepare for exams effectively
- Teachers create practice materials
- Educational institutions analyze curriculum trends
- Researchers study exam patterns

---

**Made with ❤️ for better exam preparation**
