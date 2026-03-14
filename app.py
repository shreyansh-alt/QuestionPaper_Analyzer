
import streamlit as st
import pytesseract
from PIL import Image
import plotly.graph_objects as go
import plotly.express as px
import PyPDF2
from sklearn.feature_extraction.text import TfidfVectorizer
import nltk
from nltk.corpus import stopwords
import string
import json
from question_generator import QuestionGenerator

# ==================== SETUP ====================
try:
    stop_words = set(stopwords.words("english"))
except LookupError:
    nltk.download("stopwords")
    stop_words = set(stopwords.words("english"))

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Page config
st.set_page_config(
    page_title="📊 Exam Predictor",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ==================== SIDEBAR ====================
st.sidebar.title("⚙️ Settings")
st.sidebar.markdown("---")

analysis_mode = st.sidebar.radio(
    "Select Mode",
    ["📈 Analyze Papers", "❓ Generate Questions", "📝 Generate Full Paper"],
)

st.sidebar.markdown("---")
st.sidebar.info(
    """
    **Exam Predictor** helps you:
    - Analyze past exam papers
    - Identify important topics
    - Generate practice questions
    - Create complete question papers
    """
)

# ==================== MAIN TITLE ====================
col1, col2 = st.columns([3, 1])
with col1:
    st.title("📊 AI Exam Predictor")
    st.markdown(
        "Analyze exam papers, predict trends, and generate custom questions"
    )

# ==================== MODE 1: ANALYZE PAPERS ====================
if analysis_mode == "📈 Analyze Papers":
    st.header("📈 Analyze Exam Papers")
    st.markdown(
        "Upload past question papers to analyze topics and trends."
    )

    uploaded_files = st.file_uploader(
        "Upload PDF or Image Files",
        type=["pdf", "png", "jpg", "jpeg"],
        accept_multiple_files=True,
    )

    if uploaded_files:
        text = ""

        with st.spinner("📖 Extracting text..."):
            for file in uploaded_files:
                if file.type == "application/pdf":
                    pdf_reader = PyPDF2.PdfReader(file)
                    for page in pdf_reader.pages:
                        extracted = page.extract_text()
                        if extracted:
                            text += extracted
                else:
                    image = Image.open(file)
                    extracted_text = pytesseract.image_to_string(image)
                    text += extracted_text

        if not text.strip():
            st.error("❌ No readable text found in uploaded files.")
            st.stop()

        # Preprocess
        words = text.lower().split()
        filtered_words = [
            word.strip(string.punctuation)
            for word in words
            if word not in stop_words and word not in string.punctuation
        ]

        if len(filtered_words) < 5:
            st.warning("⚠️ Not enough meaningful text detected.")
            st.stop()

        # TF-IDF Analysis
        vectorizer = TfidfVectorizer(max_features=15)
        X = vectorizer.fit_transform([" ".join(filtered_words)])

        feature_names = vectorizer.get_feature_names_out()
        scores = X.toarray()[0]

        sorted_indices = sorted(
            range(len(scores)), key=lambda i: scores[i], reverse=True
        )
        sorted_topics = [feature_names[i] for i in sorted_indices]
        sorted_scores = [scores[i] for i in sorted_indices]

        # ==================== METRICS ====================
        st.subheader("📊 Analysis Results")
        col1, col2, col3, col4 = st.columns(4)

        col1.metric("📚 Topics Found", len(sorted_topics))
        col2.metric("🔤 Words Processed", len(filtered_words))
        col3.metric("📄 Files Analyzed", len(uploaded_files))
        col4.metric("📖 Unique Topics", len(set(sorted_topics)))

        # ==================== VISUALIZATIONS ====================
        st.markdown("---")

        # Bar chart - Topics importance
        fig_bar = go.Figure(
            data=[
                go.Bar(
                    x=sorted_topics,
                    y=sorted_scores,
                    marker=dict(
                        color=sorted_scores,
                        colorscale="Viridis",
                        showscale=True,
                        colorbar=dict(title="Importance"),
                    ),
                )
            ]
        )
        fig_bar.update_layout(
            title="📊 Topic Importance Scores",
            xaxis_title="Topics",
            yaxis_title="TF-IDF Score",
            height=400,
            hovermode="x unified",
        )
        st.plotly_chart(fig_bar, use_container_width=True)

        # Pie chart - Topic distribution
        col1, col2 = st.columns(2)

        with col1:
            fig_pie = go.Figure(
                data=[
                    go.Pie(
                        labels=sorted_topics[:8],
                        values=sorted_scores[:8],
                        marker=dict(
                            colors=px.colors.sequential.Viridis
                        ),
                    )
                ]
            )
            fig_pie.update_layout(
                title="🥧 Top 8 Topics Distribution",
                height=400,
            )
            st.plotly_chart(fig_pie, use_container_width=True)

        with col2:
            # Study Plan
            topic_data = {topic: score for topic, score in zip(sorted_topics, sorted_scores)}
            
            st.subheader("📚 Study Plan")
            sorted_topics_by_score = sorted(
                topic_data.items(), key=lambda x: x[1], reverse=True
            )

            with st.container():
                st.markdown("### Focus on these topics first:")
                for i, (topic, score) in enumerate(sorted_topics_by_score[:5], 1):
                    st.markdown(
                        f"**{i}. {topic.title()}** - Importance: {score:.2%}"
                    )

        # ==================== TABLE VIEW ====================
        st.markdown("---")
        st.subheader("📋 Detailed Topic Analysis")

        table_data = {
            "Rank": list(range(1, len(sorted_topics) + 1)),
            "Topic": sorted_topics,
            "Score": [f"{s:.4f}" for s in sorted_scores],
            "Importance": [f"{s/sum(sorted_scores)*100:.1f}%" for s in sorted_scores],
        }

        st.dataframe(table_data, use_container_width=True)

        # ==================== STORE TOPICS FOR NEXT STEP ====================
        st.session_state.analyzed_topics = sorted_topics
        st.session_state.topic_scores = sorted_scores

# ==================== MODE 2: GENERATE QUESTIONS ====================
elif analysis_mode == "❓ Generate Questions":
    st.header("❓ Generate Practice Questions")
    st.markdown("Create custom practice questions based on detected topics.")

    col1, col2 = st.columns([2, 1])

    with col1:
        # Input topics
        if hasattr(st.session_state, "analyzed_topics"):
            topics = st.multiselect(
                "Select Topics:",
                st.session_state.analyzed_topics,
                default=st.session_state.analyzed_topics[:5],
            )
        else:
            topics_input = st.text_area(
                "Enter topics (comma-separated):",
                placeholder="e.g., Algebra, Calculus, Probability",
            )
            topics = [t.strip() for t in topics_input.split(",") if t.strip()]

    with col2:
        st.markdown("### Options")
        num_questions = st.slider("Number of Questions", 5, 50, 10)
        difficulty = st.selectbox("Difficulty", ["easy", "medium", "hard", "mixed"])

    col1, col2, col3 = st.columns(3)

    with col1:
        q_multiple = st.checkbox("Multiple Choice", value=True)
    with col2:
        q_short = st.checkbox("Short Answer", value=True)
    with col3:
        q_essay = st.checkbox("Essay", value=False)

    question_types = []
    if q_multiple:
        question_types.append("multiple_choice")
    if q_short:
        question_types.append("short_answer")
    if q_essay:
        question_types.append("essay")

    if st.button("🎯 Generate Questions", key="gen_questions"):
        if not topics:
            st.error("Please select or enter at least one topic")
        else:
            with st.spinner("🔄 Generating questions..."):
                questions = QuestionGenerator.generate_questions(
                    topics=topics,
                    num_questions=num_questions,
                    question_types=question_types,
                    difficulty=difficulty,
                )

            if questions:
                st.success(f"✅ Generated {len(questions)} questions!")

                # Display questions
                for i, q in enumerate(questions, 1):
                    with st.expander(
                        f"❓ Q{i}: {q['question'][:60]}... ({q['type'].replace('_', ' ').title()}) - {q['difficulty'].title()}"
                    ):
                        st.markdown(f"**Question:** {q['question']}")
                        st.markdown(f"**Type:** {q['type'].replace('_', ' ').title()}")
                        st.markdown(f"**Difficulty:** {q['difficulty'].title()}")
                        st.markdown(f"**Marks:** {q['marks']}")
                        st.markdown(f"**Topic:** {q['topic'].title()}")

                        if q["type"] == "multiple_choice":
                            st.markdown("**Options:**")
                            for j, option in enumerate(q["options"], 1):
                                st.markdown(f"- {option}")

                        st.markdown(f"**Sample Answer:** {q['sample_answer']}")

                # Download button
                col1, col2 = st.columns(2)
                with col1:
                    if st.button("📥 Download as JSON"):
                        st.download_button(
                            label="Download Questions JSON",
                            data=json.dumps(questions, indent=2),
                            file_name="questions.json",
                            mime="application/json",
                        )

# ==================== MODE 3: GENERATE FULL PAPER ====================
elif analysis_mode == "📝 Generate Full Paper":
    st.header("📝 Generate Complete Question Paper")
    st.markdown("Create a full exam paper with proper structure and distribution.")

    col1, col2 = st.columns([2, 1])

    with col1:
        if hasattr(st.session_state, "analyzed_topics"):
            topics = st.multiselect(
                "Select Topics for Paper:",
                st.session_state.analyzed_topics,
                default=st.session_state.analyzed_topics[:5],
            )
        else:
            topics_input = st.text_area(
                "Enter topics (comma-separated):",
                placeholder="e.g., Algebra, Calculus, Probability",
            )
            topics = [t.strip() for t in topics_input.split(",") if t.strip()]

    with col2:
        st.markdown("### Paper Settings")
        total_marks = st.slider("Total Marks", 25, 200, 100)

    # Question distribution
    st.subheader("Question Distribution")
    col1, col2, col3 = st.columns(3)

    with col1:
        mc_dist = st.slider("Multiple Choice %", 0, 100, 20)
    with col2:
        sa_dist = st.slider("Short Answer %", 0, 100, 50)
    with col3:
        essay_dist = st.slider("Essay %", 0, 100, 30)

    # Normalize distribution
    total_dist = mc_dist + sa_dist + essay_dist
    if total_dist > 0:
        distribution = {
            "multiple_choice": mc_dist / total_dist,
            "short_answer": sa_dist / total_dist,
            "essay": essay_dist / total_dist,
        }
    else:
        distribution = None

    if st.button("📄 Generate Question Paper"):
        if not topics:
            st.error("Please select or enter at least one topic")
        else:
            with st.spinner("📝 Creating question paper..."):
                questions, metadata = QuestionGenerator.generate_question_paper(
                    topics=topics,
                    total_marks=total_marks,
                    question_distribution=distribution,
                )

            st.success(f"✅ Paper generated with {len(questions)} questions!")

            # Display metadata
            col1, col2, col3, col4 = st.columns(4)
            col1.metric("📝 Total Questions", metadata["total_questions"])
            col2.metric("⭐ Total Marks", metadata["total_marks"])
            col3.metric("📚 Topics Covered", len(metadata["topics_covered"]))
            col4.metric("🎯 Question Types", 3)

            # Difficulty distribution
            st.subheader("📊 Difficulty Distribution")
            difficulty_data = metadata["difficulty_distribution"]

            fig = go.Figure(
                data=[
                    go.Bar(
                        x=list(difficulty_data.keys()),
                        y=list(difficulty_data.values()),
                        marker=dict(
                            color=["#FFB6C6", "#A0D995", "#6C5B7B"],
                        ),
                    )
                ]
            )
            fig.update_layout(
                title="Questions by Difficulty",
                xaxis_title="Difficulty Level",
                yaxis_title="Number of Questions",
                height=300,
            )
            st.plotly_chart(fig, use_container_width=True)

            # Display questions
            st.subheader("📋 Question Paper")

            # Organize by section
            sections = {}
            for q in questions:
                section = q["type"].replace("_", " ").title()
                if section not in sections:
                    sections[section] = []
                sections[section].append(q)

            for section, section_questions in sections.items():
                st.markdown(f"### **Section: {section}**")
                section_marks = sum(q["marks"] for q in section_questions)
                st.markdown(f"*Total Marks: {section_marks}*")

                for i, q in enumerate(section_questions, 1):
                    with st.expander(
                        f"{section_questions.index(q) + 1}. {q['question'][:50]}... [Marks: {q['marks']}]"
                    ):
                        st.markdown(f"**Question:** {q['question']}")

                        if q["type"] == "multiple_choice":
                            st.markdown("**Options:**")
                            for j, option in enumerate(q["options"], 1):
                                st.markdown(f"{chr(65+j-1)}. {option}")

                        st.markdown(f"**Topic:** {q['topic'].title()}")
                        st.markdown(f"**Answer:** {q['sample_answer']}")

                st.markdown("---")

            # Download button
            if st.button("📥 Download Question Paper"):
                paper_data = {
                    "metadata": metadata,
                    "questions": questions,
                }
                st.download_button(
                    label="Download Question Paper JSON",
                    data=json.dumps(paper_data, indent=2),
                    file_name="question_paper.json",
                    mime="application/json",
                )

# ==================== CUSTOM CSS ====================
st.markdown(
    """
    <style>
    .metric-box {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
        margin: 10px 0;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


