"""
FastAPI Backend for Exam Predictor
Handles document processing, analysis, and question generation
"""

from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict, Optional
import PyPDF2
from PIL import Image
import pytesseract
import io
from sklearn.feature_extraction.text import TfidfVectorizer
import nltk
from nltk.corpus import stopwords
import string

from question_generator import QuestionGenerator
from analyzer import analyze_text
from planner import generate_study_plan

# Initialize NLTK
try:
    stop_words = set(stopwords.words("english"))
except LookupError:
    nltk.download("stopwords")
    stop_words = set(stopwords.words("english"))

# Tesseract path
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Initialize FastAPI
app = FastAPI(
    title="Exam Predictor API",
    description="API for analyzing exam papers and generating questions",
    version="1.0.0",
)

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ==================== MODELS ====================
class AnalysisResponse(BaseModel):
    """Response model for document analysis"""

    topics: List[str]
    scores: List[float]
    total_words: int
    total_files: int
    study_plan: str


class QuestionGenerationRequest(BaseModel):
    """Request model for question generation"""

    topics: List[str]
    num_questions: int = 10
    question_types: List[str] = ["multiple_choice", "short_answer", "true_false"]
    difficulty: str = "mixed"


class QuestionPaperRequest(BaseModel):
    """Request model for generating a complete question paper"""

    topics: List[str]
    total_marks: int = 100
    question_distribution: Optional[Dict[str, float]] = None


class QuestionResponse(BaseModel):
    """Response model for questions"""

    questions: List[Dict]
    metadata: Optional[Dict] = None


# ==================== UTILITY FUNCTIONS ====================
def extract_text_from_pdf(file) -> str:
    """Extract text from PDF file"""
    text = ""
    pdf_reader = PyPDF2.PdfReader(file)
    for page in pdf_reader.pages:
        extracted = page.extract_text()
        if extracted:
            text += extracted
    return text


def extract_text_from_image(file) -> str:
    """Extract text from image file using OCR"""
    image = Image.open(io.BytesIO(file))
    text = pytesseract.image_to_string(image)
    return text


def preprocess_text(text: str) -> tuple:
    """
    Preprocess text and return filtered words and topics

    Returns:
        Tuple of (filtered_words, topics, scores)
    """
    # Convert to lowercase and split
    words = text.lower().split()

    # Remove stopwords and punctuation
    filtered_words = [
        word.strip(string.punctuation)
        for word in words
        if word not in stop_words and word not in string.punctuation
    ]

    if len(filtered_words) < 5:
        return filtered_words, [], []

    # TF-IDF Analysis
    vectorizer = TfidfVectorizer(max_features=15)
    X = vectorizer.fit_transform([" ".join(filtered_words)])

    feature_names = vectorizer.get_feature_names_out()
    scores = X.toarray()[0]

    # Sort topics
    sorted_indices = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)
    sorted_topics = [feature_names[i] for i in sorted_indices]
    sorted_scores = [scores[i] for i in sorted_indices]

    return filtered_words, sorted_topics, sorted_scores


# ==================== API ENDPOINTS ====================
@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Exam Predictor API",
        "version": "1.0.0",
        "endpoints": {
            "analyze": "/analyze",
            "generate_questions": "/generate_questions",
            "generate_paper": "/generate_paper",
            "health": "/health",
        },
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}


@app.post("/analyze", response_model=AnalysisResponse)
async def analyze_documents(files: List[UploadFile] = File(...)):
    """
    Analyze uploaded documents and extract topics

    Args:
        files: List of PDF or image files

    Returns:
        Analysis results with topics and study plan
    """
    if not files:
        raise HTTPException(status_code=400, detail="No files provided")

    text = ""

    # Extract text from all files
    for file in files:
        if file.content_type == "application/pdf":
            content = await file.read()
            pdf_text = extract_text_from_pdf(io.BytesIO(content))
            text += pdf_text
        elif file.content_type.startswith("image/"):
            content = await file.read()
            image_text = extract_text_from_image(content)
            text += image_text

    if not text.strip():
        raise HTTPException(status_code=400, detail="No readable text found in files")

    # Preprocess and analyze
    filtered_words, topics, scores = preprocess_text(text)

    if not topics:
        raise HTTPException(status_code=400, detail="Not enough meaningful text")

    # Generate study plan
    topic_data = {topic: score for topic, score in zip(topics, scores)}
    study_plan = generate_study_plan(topic_data)

    return AnalysisResponse(
        topics=topics,
        scores=[float(s) for s in scores],
        total_words=len(filtered_words),
        total_files=len(files),
        study_plan=study_plan,
    )


@app.post("/generate_questions", response_model=QuestionResponse)
async def generate_questions(request: QuestionGenerationRequest):
    """
    Generate exam questions based on topics

    Args:
        request: QuestionGenerationRequest with topics and parameters

    Returns:
        Generated questions
    """
    if not request.topics:
        raise HTTPException(status_code=400, detail="Topics are required")

    questions = QuestionGenerator.generate_questions(
        topics=request.topics,
        num_questions=request.num_questions,
        question_types=request.question_types,
        difficulty=request.difficulty,
    )

    return QuestionResponse(
        questions=questions,
        metadata={
            "total_questions": len(questions),
            "topics": request.topics,
            "difficulty": request.difficulty,
        },
    )


@app.post("/generate_paper", response_model=QuestionResponse)
async def generate_question_paper(request: QuestionPaperRequest):
    """
    Generate a complete question paper

    Args:
        request: QuestionPaperRequest with topics and distribution

    Returns:
        Complete question paper with metadata
    """
    if not request.topics:
        raise HTTPException(status_code=400, detail="Topics are required")

    questions, metadata = QuestionGenerator.generate_question_paper(
        topics=request.topics,
        total_marks=request.total_marks,
        question_distribution=request.question_distribution,
    )

    return QuestionResponse(questions=questions, metadata=metadata)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
