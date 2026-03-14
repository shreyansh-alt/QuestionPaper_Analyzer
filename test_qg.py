from question_generator import QuestionGenerator

print("Testing question generator...")
qg = QuestionGenerator()
print(f"QuestionGenerator created: {qg}")

# Test with positional argument (correct way based on signature)
try:
    print("\nTest 1: Calling with num_questions=1 as keyword")
    questions = qg.generate_questions(["Algebra"], num_questions=1)
    print(f"Success! Generated {len(questions)} questions")
    print(f"Question: {questions[0]['question']}")
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
