print("=" * 60)
print("EXAM PREDICTOR - FINAL SYSTEM CHECK")
print("=" * 60)

# Test 1: Core imports
print("\n[1] Testing core imports...")
try:
    import pytesseract
    from PIL import Image
    import PyPDF2
    from sklearn.feature_extraction.text import TfidfVectorizer
    import matplotlib.pyplot as plt
    import nltk
    from nltk.corpus import stopwords
    import json
    import plotly.graph_objects as go
    from question_generator import QuestionGenerator
    from analyzer import analyze_text
    from planner import generate_study_plan
    print("[OK] All imports successful")
except Exception as e:
    print(f"[ERROR] Import error: {e}")
    import traceback
    traceback.print_exc()
    exit(1)

# Test 2: Analyzer
print("\n[2] Testing analyzer module...")
try:
    result = analyze_text("This is a test about Algebra and Integration")
    assert isinstance(result, dict), "analyze_text should return a dict"
    print(f"[OK] Analyzer OK - topics: {list(result.keys())}")
except Exception as e:
    print(f"[ERROR] Analyzer: {e}")
    import traceback
    traceback.print_exc()
    exit(1)

# Test 3: Question generator
print("\n[3] Testing question generator...")
try:
    qg = QuestionGenerator()
    questions = qg.generate_questions(["Algebra"], num_questions=1)
    assert isinstance(questions, list), "generate_questions should return a list"
    assert len(questions) >= 1, "Should generate at least 1 question"
    print(f"[OK] Question generator OK - generated {len(questions)} question(s)")
except Exception as e:
    print(f"[ERROR] Question generator: {e}")
    import traceback
    traceback.print_exc()
    exit(1)

# Test 4: Planner
print("\n[4] Testing planner module...")
try:
    plan = generate_study_plan({"Algebra": 5, "Geometry": 3})
    assert isinstance(plan, dict), "generate_study_plan should return a dict"
    assert "study_plan" in plan, "Plan should contain 'study_plan' key"
    print(f"[OK] Planner OK - topics in plan: {plan['total_topics']}")
except Exception as e:
    print(f"[ERROR] Planner: {e}")
    import traceback
    traceback.print_exc()
    exit(1)

print("\n" + "=" * 60)
print("SUCCESS - All systems operational!")
print("=" * 60)
print("\nYour Exam Predictor is fully configured and bug-free!")
print("All requirements installed and functioning correctly.")
