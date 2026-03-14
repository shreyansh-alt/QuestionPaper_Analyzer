"""
Test/Example script for Exam Predictor
Demonstrates how to use the question generator programmatically
"""

from question_generator import QuestionGenerator
import json


def test_question_generation():
    """Test basic question generation"""
    print("=" * 60)
    print("TEST 1: Generate Individual Questions")
    print("=" * 60)

    topics = ["Algebra", "Calculus", "Probability"]

    questions = QuestionGenerator.generate_questions(
        topics=topics,
        num_questions=5,
        question_types=["multiple_choice", "short_answer"],
        difficulty="mixed",
    )

    print(f"\n✅ Generated {len(questions)} questions\n")

    for i, q in enumerate(questions, 1):
        print(f"\nQuestion {i}:")
        print(f"  Type: {q['type']}")
        print(f"  Difficulty: {q['difficulty']}")
        print(f"  Topic: {q['topic']}")
        print(f"  Marks: {q['marks']}")
        print(f"  Question: {q['question']}")
        
        if q["type"] == "multiple_choice":
            print(f"  Options: {q['options']}")
        
        print(f"  Sample Answer: {q['sample_answer']}")

    return questions


def test_question_paper_generation():
    """Test complete question paper generation"""
    print("\n\n" + "=" * 60)
    print("TEST 2: Generate Complete Question Paper")
    print("=" * 60)

    topics = ["Algebra", "Calculus", "Probability", "Statistics", "Geometry"]
    
    questions, metadata = QuestionGenerator.generate_question_paper(
        topics=topics,
        total_marks=100,
        question_distribution={
            "multiple_choice": 0.2,
            "short_answer": 0.5,
            "essay": 0.3,
        },
    )

    print(f"\n✅ Generated question paper\n")
    print(f"Total Questions: {metadata['total_questions']}")
    print(f"Total Marks: {metadata['total_marks']}")
    print(f"Topics Covered: {len(metadata['topics_covered'])}")
    
    print(f"\nDifficulty Distribution:")
    for difficulty, count in metadata['difficulty_distribution'].items():
        print(f"  {difficulty.title()}: {count} questions")

    print(f"\nQuestions by Type:")
    types = {}
    for q in questions:
        q_type = q['type']
        types[q_type] = types.get(q_type, 0) + 1
    
    for q_type, count in types.items():
        print(f"  {q_type.replace('_', ' ').title()}: {count}")

    # Show first 3 questions as sample
    print("\n\nSample Questions from Paper:")
    for i, q in enumerate(questions[:3], 1):
        print(f"\n{i}. {q['question'][:60]}...")
        print(f"   Type: {q['type']}, Marks: {q['marks']}")

    return questions, metadata


def test_difficulty_distribution():
    """Test question generation with specific difficulty"""
    print("\n\n" + "=" * 60)
    print("TEST 3: Generate Questions by Difficulty Level")
    print("=" * 60)

    topics = ["Physics", "Chemistry"]

    for difficulty in ["easy", "medium", "hard"]:
        questions = QuestionGenerator.generate_questions(
            topics=topics,
            num_questions=2,
            question_types=["short_answer"],
            difficulty=difficulty,
        )
        
        print(f"\n{difficulty.upper()} Questions:")
        for q in questions:
            print(f"  - {q['question'][:50]}... (Marks: {q['marks']})")


def test_export_json():
    """Test exporting questions as JSON"""
    print("\n\n" + "=" * 60)
    print("TEST 4: Export as JSON")
    print("=" * 60)

    topics = ["History", "Geography"]
    
    questions = QuestionGenerator.generate_questions(
        topics=topics,
        num_questions=3,
        question_types=["multiple_choice"],
        difficulty="medium",
    )

    # Export to JSON
    json_output = json.dumps(questions, indent=2)
    
    print(f"\n✅ Exported to JSON:\n")
    print(json_output[:500] + "...\n")

    # Save to file
    with open("sample_questions.json", "w") as f:
        json.dump(questions, f, indent=2)
    
    print("✅ Saved to 'sample_questions.json'")


def test_api_integration():
    """Test data format suitable for API"""
    print("\n\n" + "=" * 60)
    print("TEST 5: API Response Format")
    print("=" * 60)

    topics = ["Mathematics", "Science"]
    
    questions = QuestionGenerator.generate_questions(
        topics=topics,
        num_questions=2,
        question_types=["essay", "true_false"],
        difficulty="hard",
    )

    api_response = {
        "questions": questions,
        "metadata": {
            "total_questions": len(questions),
            "topics": topics,
            "difficulty": "hard",
        }
    }

    print(f"\n✅ API Response Format:\n")
    print(json.dumps(api_response, indent=2)[:600] + "...\n")


def run_all_tests():
    """Run all tests"""
    print("\n" + "=" * 60)
    print("EXAM PREDICTOR - QUESTION GENERATOR TESTS")
    print("=" * 60)

    try:
        test_question_generation()
        test_question_paper_generation()
        test_difficulty_distribution()
        test_export_json()
        test_api_integration()

        print("\n\n" + "=" * 60)
        print("✅ ALL TESTS COMPLETED SUCCESSFULLY!")
        print("=" * 60)
        print("\nNext Steps:")
        print("1. Run: streamlit run app.py")
        print("2. Upload exam papers in the 'Analyze Papers' tab")
        print("3. Generate questions from identified topics")
        print("4. Create complete question papers")
        print("\n")

    except Exception as e:
        print(f"\n❌ ERROR: {str(e)}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    run_all_tests()
