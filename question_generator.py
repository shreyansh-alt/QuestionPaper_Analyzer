"""
Question Generator Module
Generates exam questions based on detected topics and keywords
"""

import random
from typing import List, Dict, Tuple


class QuestionGenerator:
    """Generate various types of questions based on topics and difficulty levels"""

    # Question templates for different types
    QUESTION_TEMPLATES = {
        "multiple_choice": [
            "What is the primary concept of {topic}?",
            "Which of the following best describes {topic}?",
            "In the context of {topic}, what is most important?",
            "How does {topic} relate to {related_topic}?",
            "What are the key principles of {topic}?",
            "Explain the fundamental aspects of {topic}.",
            "What is the relationship between {topic} and {related_topic}?",
            "Which statement about {topic} is correct?",
            "How can {topic} be applied in practice?",
            "What distinguishes {topic} from {related_topic}?",
            "What is the primary purpose of {topic}?",
            "Which characteristic defines {topic}?",
            "How is {topic} implemented in real-world scenarios?",
            "What are the limitations of {topic}?",
            "How does understanding {topic} benefit {related_topic}?",
        ],
        "short_answer": [
            "Explain {topic} in 2-3 sentences.",
            "Define {topic} and provide an example.",
            "What is the significance of {topic}?",
            "Describe the main features of {topic}.",
            "How would you apply {topic} in practice?",
            "What are the advantages of {topic}?",
            "What challenges are associated with {topic}?",
            "How does {topic} connect to {related_topic}?",
            "What is the impact of {topic} on the field?",
            "List the key characteristics of {topic}.",
            "How would you explain {topic} to a beginner?",
            "What are the different approaches to {topic}?",
            "Why is {topic} important in this subject?",
            "What are practical examples of {topic}?",
            "How has {topic} evolved over time?",
        ],
        "essay": [
            "Discuss the importance of {topic} in detail.",
            "Analyze {topic} and its implications.",
            "Compare and contrast {topic} with {related_topic}.",
            "Evaluate the effectiveness of {topic}.",
            "Provide a comprehensive overview of {topic}.",
            "Critically examine the role of {topic} in modern practice.",
            "Assess the advantages and disadvantages of {topic}.",
            "Explore the relationship between {topic} and {related_topic}.",
            "Discuss the historical development of {topic}.",
            "Analyze how {topic} impacts {related_topic}.",
            "Evaluate the future prospects of {topic}.",
            "Discuss the ethical considerations of {topic}.",
            "Examine the theoretical frameworks underlying {topic}.",
            "Analyze the practical applications of {topic}.",
            "Discuss how {topic} has transformed the field.",
        ],
        "true_false": [
            "{topic} is a fundamental concept in this subject.",
            "Understanding {topic} is essential for this exam.",
            "{topic} has limited practical applications.",
            "{topic} and {related_topic} are closely related.",
            "{topic} was developed in the last decade.",
            "Mastering {topic} is simple and straightforward.",
            "{topic} is only applicable in academic settings.",
            "The principles of {topic} are universally accepted.",
            "{topic} requires advanced knowledge of {related_topic}.",
            "Modern applications have made {topic} obsolete.",
            "{topic} is an emerging field of study.",
            "Understanding {related_topic} is prerequisite to {topic}.",
            "{topic} has multiple valid interpretations.",
            "Professionals in this field must understand {topic}.",
            "{topic} is used exclusively in theoretical research.",
        ],
    }

    SAMPLE_ANSWERS = {
        "multiple_choice": [
            "A fundamental principle that governs the subject.",
            "An essential concept for understanding the material.",
            "A key framework for analysis.",
            "A core mechanism in the system.",
            "A foundational theory underlying modern practice.",
            "A critical component of the field.",
            "An important methodology for solving problems.",
            "A primary framework used by professionals.",
            "An essential tool for implementation.",
            "A key principle for success in the field.",
        ],
        "short_answer": [
            "A foundational principle that underpins the subject.",
            "An important concept with widespread applications.",
            "A critical element in understanding the domain.",
            "A significant contributor to the field.",
            "A core methodology used across industries.",
            "An essential framework for problem-solving.",
            "An important theory with practical implications.",
            "A key concept for advanced study.",
            "An influential approach to modern challenges.",
            "A critical skill for professionals.",
        ],
    }

    DIFFICULTY_LEVELS = {
        "easy": {"keywords": ["basic", "fundamental", "define"], "weight": 0.3},
        "medium": {"keywords": ["explain", "describe", "apply"], "weight": 0.5},
        "hard": {"keywords": ["analyze", "evaluate", "compare"], "weight": 0.2},
    }

    @staticmethod
    def generate_questions(
        topics: List[str],
        num_questions: int = 10,
        question_types: List[str] = None,
        difficulty: str = "mixed",
    ) -> List[Dict]:
        """
        Generate exam questions based on topics (with no repeating questions)

        Args:
            topics: List of topics extracted from the question papers
            num_questions: Number of questions to generate
            question_types: Types of questions (multiple_choice, short_answer, essay, true_false)
            difficulty: Difficulty level (easy, medium, hard, mixed)

        Returns:
            List of generated questions with metadata
        """

        if question_types is None:
            question_types = ["multiple_choice", "short_answer", "true_false"]

        if not topics:
            return []

        questions = []
        generated_question_texts = set()  # Track unique question texts
        topic_pool = topics * (
            (num_questions // len(topics)) + 1
        )  # Repeat topics to ensure diversity
        random.shuffle(topic_pool)

        # Create template slots for each question type
        template_slots = {}
        for q_type in question_types:
            template_slots[q_type] = list(range(len(QuestionGenerator.QUESTION_TEMPLATES[q_type])))
            random.shuffle(template_slots[q_type])

        attempts = 0
        max_attempts = num_questions * 10  # Prevent infinite loops

        for i in range(num_questions):
            if attempts > max_attempts:
                break

            topic = topic_pool[i % len(topic_pool)]
            related_topic = (
                topic_pool[(i + 1) % len(topic_pool)]
                if len(topic_pool) > 1
                else topic
            )

            # Select question type
            q_type = random.choice(question_types)

            # Determine difficulty
            if difficulty == "mixed":
                q_difficulty = random.choices(
                    ["easy", "medium", "hard"],
                    weights=[0.3, 0.5, 0.2],
                )[0]
            else:
                q_difficulty = difficulty

            # Get template, cycling through available templates
            templates = QuestionGenerator.QUESTION_TEMPLATES[q_type]
            if template_slots[q_type]:
                template_idx = template_slots[q_type].pop(0)
            else:
                # Replenish templates if we've used them all
                template_slots[q_type] = list(range(len(templates)))
                random.shuffle(template_slots[q_type])
                template_idx = template_slots[q_type].pop(0)

            template = templates[template_idx]
            question_text = template.format(topic=topic, related_topic=related_topic)

            # Check if this question was already generated
            if question_text in generated_question_texts:
                attempts += 1
                i -= 1  # Retry this iteration
                continue

            generated_question_texts.add(question_text)

            # Generate sample answer
            sample_answer = random.choice(
                QuestionGenerator.SAMPLE_ANSWERS.get(q_type, [""])
            )

            question_obj = {
                "id": len(questions) + 1,
                "question": question_text,
                "type": q_type,
                "difficulty": q_difficulty,
                "topic": topic,
                "sample_answer": sample_answer,
                "marks": QuestionGenerator._get_marks_by_difficulty(q_difficulty, q_type),
            }

            if q_type == "multiple_choice":
                question_obj["options"] = QuestionGenerator._generate_options(
                    sample_answer
                )

            questions.append(question_obj)
            attempts = 0

        return questions

    @staticmethod
    def _generate_options(correct_answer: str) -> List[str]:
        """Generate multiple choice options"""
        distractors = [
            "An irrelevant concept",
            "The opposite principle",
            "A superficial interpretation",
        ]
        options = [correct_answer] + random.sample(distractors, 3)
        random.shuffle(options)
        return options

    @staticmethod
    def _get_marks_by_difficulty(
        difficulty: str, question_type: str
    ) -> int:
        """Get marks allocated based on difficulty and type"""
        marks_map = {
            "multiple_choice": {"easy": 1, "medium": 1, "hard": 2},
            "short_answer": {"easy": 2, "medium": 3, "hard": 4},
            "essay": {"easy": 5, "medium": 7, "hard": 10},
            "true_false": {"easy": 0.5, "medium": 1, "hard": 1},
        }
        return marks_map.get(question_type, {}).get(difficulty, 1)

    @staticmethod
    def generate_question_paper(
        topics: List[str],
        total_marks: int = 100,
        question_distribution: Dict = None,
    ) -> Tuple[List[Dict], Dict]:
        """
        Generate a complete question paper

        Args:
            topics: List of topics
            total_marks: Total marks for the paper
            question_distribution: Custom distribution of question types

        Returns:
            Tuple of (questions, paper_metadata)
        """

        if question_distribution is None:
            question_distribution = {
                "multiple_choice": 0.2,
                "short_answer": 0.5,
                "essay": 0.3,
            }

        questions = []
        current_marks = 0

        for q_type, percentage in question_distribution.items():
            target_marks = int(total_marks * percentage)
            count = 0

            while current_marks < target_marks:
                q = QuestionGenerator.generate_questions(
                    topics, num_questions=1, question_types=[q_type], difficulty="mixed"
                )[0]
                questions.append(q)
                current_marks += q["marks"]
                count += 1

        # Shuffle questions
        random.shuffle(questions)

        # Renumber
        for i, q in enumerate(questions):
            q["id"] = i + 1

        metadata = {
            "total_questions": len(questions),
            "total_marks": current_marks,
            "topics_covered": topics,
            "difficulty_distribution": {
                "easy": sum(
                    1 for q in questions if q["difficulty"] == "easy"
                ),
                "medium": sum(
                    1 for q in questions if q["difficulty"] == "medium"
                ),
                "hard": sum(1 for q in questions if q["difficulty"] == "hard"),
            },
        }

        return questions, metadata
