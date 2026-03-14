from question_generator import QuestionGenerator

print("Testing Question Generator - Duplicate Prevention")
print("=" * 60)

# Generate 20 questions to test for duplicates
topics = ["Algebra", "Geometry", "Trigonometry"]
questions = QuestionGenerator.generate_questions(
    topics=topics,
    num_questions=20
)

print(f"\nGenerated {len(questions)} questions\n")

# Check for duplicates
question_texts = [q['question'] for q in questions]
unique_questions = set(question_texts)

print(f"Total questions: {len(question_texts)}")
print(f"Unique questions: {len(unique_questions)}")

if len(question_texts) == len(unique_questions):
    print("\n[OK] All questions are unique - NO DUPLICATES!")
else:
    duplicates = len(question_texts) - len(unique_questions)
    print(f"\n[WARNING] Found {duplicates} duplicate questions")
    
    # Show duplicates if any
    from collections import Counter
    counts = Counter(question_texts)
    for q, count in counts.items():
        if count > 1:
            print(f"  Repeated {count} times: {q}")

print("\n" + "=" * 60)
print("Sample Questions:")
print("=" * 60)
for i, q in enumerate(questions[:5], 1):
    print(f"\n{i}. [{q['type'].upper()}] {q['question']}")
    print(f"   Topic: {q['topic']} | Difficulty: {q['difficulty']}")
