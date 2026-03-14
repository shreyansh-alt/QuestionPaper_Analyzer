"""
Configuration file for Exam Predictor Application
Centralized settings for easy customization
"""

# ==================== PATHS ====================
TESSERACT_PATH = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
UPLOAD_FOLDER = "./uploads"
OUTPUT_FOLDER = "./outputs"

# ==================== TF-IDF SETTINGS ====================
TF_IDF_MAX_FEATURES = 15  # Maximum topics to extract
MIN_TEXT_LENGTH = 5  # Minimum words required
TF_IDF_MIN_DF = 1  # Minimum document frequency
TF_IDF_MAX_DF = 1.0  # Maximum document frequency

# ==================== QUESTION GENERATION ====================
DEFAULT_NUM_QUESTIONS = 10
MAX_QUESTIONS = 100
MIN_QUESTIONS = 1

# Question type weights (for mixed difficulty)
QUESTION_TYPE_WEIGHTS = {
    "multiple_choice": 0.3,
    "short_answer": 0.5,
    "essay": 0.2,
}

# Difficulty distribution
DIFFICULTY_DISTRIBUTION = {
    "easy": 0.3,
    "medium": 0.5,
    "hard": 0.2,
}

# Marks allocation
MARKS_BY_DIFFICULTY = {
    "multiple_choice": {"easy": 1, "medium": 1, "hard": 2},
    "short_answer": {"easy": 2, "medium": 3, "hard": 4},
    "essay": {"easy": 5, "medium": 7, "hard": 10},
    "true_false": {"easy": 0.5, "medium": 1, "hard": 1},
}

# ==================== QUESTION PAPER SETTINGS ====================
DEFAULT_TOTAL_MARKS = 100
MIN_TOTAL_MARKS = 25
MAX_TOTAL_MARKS = 200

# Default question distribution for papers
DEFAULT_QUESTION_DISTRIBUTION = {
    "multiple_choice": 0.2,  # 20%
    "short_answer": 0.5,     # 50%
    "essay": 0.3,            # 30%
}

# ==================== STREAMLIT SETTINGS ====================
STREAMLIT_PAGE_CONFIG = {
    "page_title": "📊 Exam Predictor",
    "page_icon": "📊",
    "layout": "wide",
    "initial_sidebar_state": "expanded",
}

# ==================== FASTAPI SETTINGS ====================
API_HOST = "0.0.0.0"
API_PORT = 8000
API_TITLE = "Exam Predictor API"
API_VERSION = "1.0.0"

# CORS Settings
CORS_ORIGINS = ["*"]  # Allow all origins
CORS_ALLOW_CREDENTIALS = True
CORS_ALLOW_METHODS = ["*"]
CORS_ALLOW_HEADERS = ["*"]

# ==================== VISUALIZATION SETTINGS ====================
CHART_HEIGHT = 400
CHART_COLOR_SCALE = "Viridis"
HIGHLIGHT_COLORS = {
    "easy": "#FFB6C6",      # Light pink
    "medium": "#A0D995",    # Light green
    "hard": "#6C5B7B",      # Dark purple
}

# ==================== TEXT PROCESSING ====================
LANGUAGE = "english"  # For stopwords
STOPWORDS_LANG = "english"

# Custom stopwords to exclude
EXTRA_STOPWORDS = set()

# ==================== SAMPLE DATA ====================
SAMPLE_TOPICS = [
    "Algebra",
    "Calculus",
    "Probability",
    "Statistics",
    "Geometry",
    "Trigonometry",
    "Physics",
    "Chemistry",
    "Biology",
    "History",
]

SAMPLE_QUESTION_TEMPLATES = {
    "multiple_choice": [
        "What is the primary concept of {topic}?",
        "Which of the following best describes {topic}?",
        "In the context of {topic}, what is most important?",
    ],
    "short_answer": [
        "Explain {topic} in 2-3 sentences.",
        "Define {topic} and provide an example.",
        "What is the significance of {topic}?",
    ],
    "essay": [
        "Discuss the importance of {topic} in detail.",
        "Analyze {topic} and its implications.",
    ],
}

# ==================== LOGGING ====================
LOG_LEVEL = "INFO"
LOG_FILE = "./logs/app.log"
ENABLE_FILE_LOGGING = False

# ==================== CACHE SETTINGS ====================
ENABLE_CACHE = True
CACHE_TTL = 3600  # Cache time-to-live in seconds (1 hour)

# ==================== FEATURE FLAGS ====================
ENABLE_API = True
ENABLE_OCR = True
ENABLE_QUESTION_GENERATION = True
ENABLE_PAPER_GENERATION = True
ENABLE_ANALYTICS = False  # Future feature

# ==================== LIMITS ====================
MAX_FILE_SIZE = 100 * 1024 * 1024  # 100 MB
MAX_FILES_PER_UPLOAD = 10
MAX_TOPICS_PER_QUERY = 20
MAX_API_REQUESTS_PER_MINUTE = 60  # Rate limiting


def get_marks_for_question(difficulty: str, question_type: str) -> int:
    """
    Get marks for a question based on difficulty and type
    
    Args:
        difficulty: "easy", "medium", or "hard"
        question_type: Type of question
        
    Returns:
        Marks allocated to the question
    """
    return MARKS_BY_DIFFICULTY.get(question_type, {}).get(difficulty, 1)


def get_question_types_for_distribution():
    """Get available question types"""
    return list(QUESTION_TYPE_WEIGHTS.keys())


def validate_total_marks(marks: int) -> bool:
    """Validate total marks for question paper"""
    return MIN_TOTAL_MARKS <= marks <= MAX_TOTAL_MARKS


def validate_num_questions(num: int) -> bool:
    """Validate number of questions"""
    return MIN_QUESTIONS <= num <= MAX_QUESTIONS
