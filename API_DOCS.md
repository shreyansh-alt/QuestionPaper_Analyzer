# 🔌 Exam Predictor API Documentation

## Overview

RESTful API built with FastAPI for programmatic access to Exam Predictor features.

## Getting Started

### Start the Server

```bash
python backend.py
```

Server runs at: `http://localhost:8000`

### API Documentation

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Endpoints

### 1. Root - `/`

**Method:** `GET`

**Description:** Get API information and available endpoints

**Response:**
```json
{
  "message": "Exam Predictor API",
  "version": "1.0.0",
  "endpoints": {
    "health": "/health",
    "analyze": "/analyze",
    "generate_questions": "/generate_questions",
    "generate_paper": "/generate_paper"
  }
}
```

---

### 2. Health Check - `/health`

**Method:** `GET`

**Description:** Check API health status

**Response:**
```json
{
  "status": "healthy"
}
```

---

### 3. Analyze Documents - `/analyze`

**Method:** `POST`

**Description:** Upload and analyze exam question papers

**Parameters:**
- `files` (multiple): PDF or image files (required)

**Request:**
```bash
curl -X POST "http://localhost:8000/analyze" \
  -F "files=@exam1.pdf" \
  -F "files=@exam2.pdf" \
  -F "files=@exam3.jpg"
```

**Response:**
```json
{
  "topics": [
    "algebra",
    "calculus",
    "probability",
    "geometry",
    "statistics"
  ],
  "scores": [0.85, 0.72, 0.68, 0.61, 0.55],
  "total_words": 2345,
  "total_files": 3,
  "study_plan": "Focus on these topics first:\n\n- algebra\n- calculus\n- probability\n..."
}
```

**Status Codes:**
- `200`: Success
- `400`: No files provided or no readable text found

---

### 4. Generate Questions - `/generate_questions`

**Method:** `POST`

**Description:** Generate practice questions based on topics

**Request Body:**
```json
{
  "topics": ["Algebra", "Calculus", "Probability"],
  "num_questions": 10,
  "question_types": ["multiple_choice", "short_answer", "essay"],
  "difficulty": "mixed"
}
```

**Parameters:**
- `topics` (array, required): List of topics
- `num_questions` (integer): Number of questions (1-100, default: 10)
- `question_types` (array): Types of questions
  - `"multiple_choice"`
  - `"short_answer"`
  - `"essay"`
  - `"true_false"`
  - Default: `["multiple_choice", "short_answer", "essay"]`
- `difficulty` (string): Difficulty level
  - `"easy"` - Basic concepts
  - `"medium"` - Applications and comparisons
  - `"hard"` - Analysis and evaluation
  - `"mixed"` - Random distribution (default)

**Request:**
```bash
curl -X POST "http://localhost:8000/generate_questions" \
  -H "Content-Type: application/json" \
  -d '{
    "topics": ["Algebra", "Calculus"],
    "num_questions": 5,
    "question_types": ["multiple_choice"],
    "difficulty": "hard"
  }'
```

**Response:**
```json
{
  "questions": [
    {
      "id": 1,
      "question": "What is the primary concept of Algebra?",
      "type": "multiple_choice",
      "difficulty": "easy",
      "topic": "Algebra",
      "sample_answer": "A fundamental principle...",
      "marks": 1,
      "options": [
        "A fundamental principle...",
        "An irrelevant concept",
        "The opposite principle",
        "A superficial interpretation"
      ]
    },
    {
      "id": 2,
      "question": "Explain Calculus in 2-3 sentences.",
      "type": "short_answer",
      "difficulty": "medium",
      "topic": "Calculus",
      "sample_answer": "An important concept...",
      "marks": 3
    }
  ],
  "metadata": {
    "total_questions": 2,
    "topics": ["Algebra", "Calculus"],
    "difficulty": "mixed"
  }
}
```

**Status Codes:**
- `200`: Success
- `400`: Topics not provided

---

### 5. Generate Question Paper - `/generate_paper`

**Method:** `POST`

**Description:** Generate a complete question paper with proper structure

**Request Body:**
```json
{
  "topics": ["Algebra", "Calculus", "Probability"],
  "total_marks": 100,
  "question_distribution": {
    "multiple_choice": 0.2,
    "short_answer": 0.5,
    "essay": 0.3
  }
}
```

**Parameters:**
- `topics` (array, required): List of topics
- `total_marks` (integer): Total marks (25-200, default: 100)
- `question_distribution` (object, optional): Question type distribution
  - Keys: `"multiple_choice"`, `"short_answer"`, `"essay"`, `"true_false"`
  - Values: Percentage as decimal (0-1)
  - Default: `{"multiple_choice": 0.2, "short_answer": 0.5, "essay": 0.3}`

**Request:**
```bash
curl -X POST "http://localhost:8000/generate_paper" \
  -H "Content-Type: application/json" \
  -d '{
    "topics": ["Mathematics", "Science"],
    "total_marks": 75,
    "question_distribution": {
      "multiple_choice": 0.15,
      "short_answer": 0.6,
      "essay": 0.25
    }
  }'
```

**Response:**
```json
{
  "questions": [
    {
      "id": 1,
      "question": "What is...",
      "type": "multiple_choice",
      "difficulty": "easy",
      "topic": "Mathematics",
      "sample_answer": "...",
      "marks": 1,
      "options": [...]
    }
  ],
  "metadata": {
    "total_questions": 15,
    "total_marks": 75,
    "topics_covered": ["Mathematics", "Science"],
    "difficulty_distribution": {
      "easy": 5,
      "medium": 7,
      "hard": 3
    }
  }
}
```

**Status Codes:**
- `200`: Success
- `400`: Topics not provided

---

## Data Models

### Question Object

```json
{
  "id": 1,
  "question": "Question text",
  "type": "multiple_choice",
  "difficulty": "medium",
  "topic": "Algebra",
  "sample_answer": "Answer text",
  "marks": 2,
  "options": ["Option 1", "Option 2", "Option 3", "Option 4"]
}
```

**Fields:**
- `id` (integer): Question number
- `question` (string): Question text
- `type` (string): Type of question
- `difficulty` (string): Difficulty level
- `topic` (string): Topic area
- `sample_answer` (string): Sample answer
- `marks` (number): Marks allocated
- `options` (array, optional): Multiple choice options

### Topics

Common topics that can be used:
- Mathematics: Algebra, Calculus, Probability, Statistics, Geometry, Trigonometry
- Science: Physics, Chemistry, Biology
- History, Geography, and others

---

## Error Handling

### Common Errors

**400 Bad Request**
```json
{
  "detail": "No files provided"
}
```

**400 Bad Request**
```json
{
  "detail": "Topics are required"
}
```

**500 Internal Server Error**
```json
{
  "detail": "Internal server error"
}
```

---

## Examples

### Example 1: Analyze and Generate Questions

```bash
# Step 1: Analyze papers
curl -X POST "http://localhost:8000/analyze" \
  -F "files=@past_paper_2023.pdf" \
  -F "files=@past_paper_2024.pdf"

# Response includes: topics and scores

# Step 2: Generate questions from identified topics
curl -X POST "http://localhost:8000/generate_questions" \
  -H "Content-Type: application/json" \
  -d '{
    "topics": ["Algebra", "Calculus", "Probability"],
    "num_questions": 20,
    "difficulty": "mixed"
  }'
```

### Example 2: Create Full Exam Paper

```bash
curl -X POST "http://localhost:8000/generate_paper" \
  -H "Content-Type: application/json" \
  -d '{
    "topics": ["Algebra", "Geometry", "Calculus"],
    "total_marks": 100,
    "question_distribution": {
      "multiple_choice": 0.2,
      "short_answer": 0.5,
      "essay": 0.3
    }
  }' | python -m json.tool > question_paper.json
```

---

## Rate Limiting

Currently, there is no built-in rate limiting. To add rate limiting, use:

```python
from slowapi import Limiter
from slowapi.util import get_remote_address

limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter
```

---

## Authentication

Currently, the API has no authentication. For production, add:

```python
from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer

security = HTTPBearer()

@app.post("/analyze")
async def analyze(credentials: HTTPAuthCredentials = Depends(security)):
    # Verify credentials
    ...
```

---

## CORS

The API allows requests from all origins. To restrict:

Edit `backend.py`:
```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # Specific origin
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

---

## Performance

### Response Times
- Document analysis: 2-10 seconds (depending on file size)
- Question generation: 1-3 seconds
- Paper generation: 2-5 seconds

### Limits
- Max file size: 100 MB
- Max files per request: 10
- Max questions: 100

---

## Integration Examples

### Python Client

```python
import requests
import json

API_URL = "http://localhost:8000"

# Analyze documents
with open("exam.pdf", "rb") as f:
    response = requests.post(
        f"{API_URL}/analyze",
        files={"files": f}
    )

topics = response.json()["topics"]

# Generate questions
response = requests.post(
    f"{API_URL}/generate_questions",
    json={
        "topics": topics[:5],
        "num_questions": 15,
        "difficulty": "mixed"
    }
)

questions = response.json()["questions"]
print(json.dumps(questions, indent=2))
```

### JavaScript/Node.js

```javascript
const API_URL = "http://localhost:8000";

// Generate questions
async function generateQuestions(topics) {
    const response = await fetch(`${API_URL}/generate_questions`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            topics: topics,
            num_questions: 10,
            difficulty: "mixed"
        })
    });
    
    return await response.json();
}

// Usage
generateQuestions(["Algebra", "Calculus"]).then(data => {
    console.log(data.questions);
});
```

---

## Troubleshooting

### Server won't start
- Check if port 8000 is available
- Verify all dependencies are installed
- Check console for error messages

### Too many requests
- Increase time between requests
- Implement client-side rate limiting
- Use asyncio for concurrent requests

### Wrong answers/questions
- Questions are templates - customize for your needs
- Modify `question_generator.py` templates
- Add domain-specific questions

---

## Support

For API issues:
1. Check server is running: `curl http://localhost:8000/health`
2. Verify request format in examples
3. Check Swagger UI at `/docs`
4. Review error messages carefully

---

**API Version: 1.0.0**
**Last Updated: 2024**
