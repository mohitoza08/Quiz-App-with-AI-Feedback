import streamlit as st
import time
import random

st.set_page_config(page_title="AI-Based Learning Speed Profiler", page_icon="", layout="centered")

st.title("Quiz App with AI Feedback")
st.markdown("### Test Your Knowledge!")

questions = {
    "Python": [
        {"q": "What is 2 + 2?", "options": ["3", "4", "5", "6"], "ans": "4"},
        {"q": "Which is a Python data type?", "options": ["int", "string", "bool", "all"], "ans": "all"},
        {"q": "How do you print in Python?", "options": ["echo", "print()", "printf", "write"], "ans": "print()"},
        {"q": "What is a list in Python?", "options": ["array", "collection of items", "number", "text"], "ans": "collection of items"},
        {"q": "What is 10 * 5?", "options": ["50", "15", "60", "40"], "ans": "50"}
    ],
    "Math": [
        {"q": "What is 5 + 3?", "options": ["6", "7", "8", "9"], "ans": "8"},
        {"q": "What is 10 - 4?", "options": ["4", "5", "6", "7"], "ans": "6"},
        {"q": "What is 3 * 7?", "options": ["21", "18", "24", "20"], "ans": "21"},
        {"q": "What is 20 / 4?", "options": ["4", "5", "6", "7"], "ans": "5"},
        {"q": "What is square of 4?", "options": ["8", "12", "16", "20"], "ans": "16"}
    ],
    "Science": [
        {"q": "What is H2O?", "options": ["Salt", "Water", "Air", "Gold"], "ans": "Water"},
        {"q": "What planet is closest to Sun?", "options": ["Venus", "Mars", "Mercury", "Earth"], "ans": "Mercury"},
        {"q": "What is the speed of light?", "options": ["300000 km/s", "150000 km/s", "500000 km/s", "100000 km/s"], "ans": "300000 km/s"},
        {"q": "What gas do plants need?", "options": ["Oxygen", "Nitrogen", "Carbon Dioxide", "Hydrogen"], "ans": "Carbon Dioxide"},
        {"q": "How many bones in human body?", "options": ["106", "206", "306", "406"], "ans": "206"}
    ]
}

if "started" not in st.session_state:
    st.session_state.started = False
if "score" not in st.session_state:
    st.session_state.score = 0
if "question_num" not in st.session_state:
    st.session_state.question_num = 0
if "answers" not in st.session_state:
    st.session_state.answers = []
if "finished" not in st.session_state:
    st.session_state.finished = False
if "api_key" not in st.session_state:
    st.session_state.api_key = ""

with st.sidebar:
    st.header("Settings")
    api_key = st.text_input("Enter Groq API Key:", type="password", help="Get free key at console.groq.com", value=st.session_state.api_key)
    if api_key:
        st.session_state.api_key = api_key
    st.markdown("---")
    st.markdown("Get your free API key at [console.groq.com](https://console.groq.com)")

if not st.session_state.started:
    subject = st.selectbox("Choose Subject", list(questions.keys()))
    
    if st.button("Start Quiz", type="primary", use_container_width=True):
        st.session_state.subject = subject
        st.session_state.quiz = questions[subject]
        st.session_state.started = True
        st.session_state.score = 0
        st.session_state.question_num = 0
        st.session_state.answers = []
        st.session_state.finished = False
        st.rerun()

elif not st.session_state.finished:
    quiz = st.session_state.quiz
    subject = st.session_state.subject
    
    if st.session_state.question_num >= len(quiz):
        st.session_state.finished = True
        st.rerun()
    
    st.markdown(f"**Subject: {subject}**")
    st.markdown(f"**Question {st.session_state.question_num + 1} of {len(quiz)}**")
    
    if st.session_state.question_num < len(quiz):
        q = quiz[st.session_state.question_num]
        
        st.markdown(f"### {q['q']}")
        
        user_answer = st.radio("Choose your answer:", q['options'], key=f"q_{st.session_state.question_num}")
        
        col1, col2 = st.columns([1, 2])
        
        if col1.button("Submit Answer", type="primary", use_container_width=True):
            is_correct = (user_answer == q['ans'])
            
            st.session_state.answers.append({
                "question": q['q'],
                "your_answer": user_answer,
                "correct_answer": q['ans'],
                "correct": is_correct
            })
            
            if is_correct:
                st.session_state.score += 1
                st.success("Correct! Great job!")
            else:
                st.error(f"Wrong! The correct answer is: {q['ans']}")
            
            time.sleep(1.5)
            st.session_state.question_num += 1
            st.rerun()
        
        if col2.button("Skip Question", use_container_width=True):
            st.session_state.answers.append({
                "question": q['q'],
                "your_answer": "Skipped",
                "correct_answer": q['ans'],
                "correct": False
            })
            st.session_state.question_num += 1
            st.rerun()

elif st.session_state.finished:
    quiz = st.session_state.quiz
    subject = st.session_state.subject
    
    st.markdown("---")
    st.markdown("## Quiz Results!")
    
    score = st.session_state.score
    total = len(quiz)
    percentage = (score / total) * 100
    
    col1, col2 = st.columns(2)
    col1.metric("Your Score", f"{score}/{total}")
    col2.metric("Percentage", f"{percentage:.0f}%")
    
    if percentage >= 80:
        st.balloons()
        st.success("Excellent! You are a star!")
    elif percentage >= 60:
        st.success("Good job! Keep learning!")
    else:
        st.info("Keep practicing! You can do it!")
    
    st.markdown("### Your Answers:")
    for i, ans in enumerate(st.session_state.answers):
        with st.expander(f"Question {i+1}: {ans['question']}"):
            st.markdown(f"**Your Answer:** {ans['your_answer']}")
            st.markdown(f"**Correct Answer:** {ans['correct_answer']}")
            if ans['correct']:
                st.success("Correct!")
            elif ans['your_answer'] == "Skipped":
                st.warning("Skipped")
            else:
                st.error("Wrong")
    
    st.markdown("---")
    st.markdown("### AI Feedback")
    
    if st.session_state.api_key:
        try:
            from groq import Groq
            
            client = Groq(api_key=st.session_state.api_key)
            
            wrong_questions = [ans for ans in st.session_state.answers if not ans['correct']]
            
            if percentage >= 80:
                performance_level = "excellent"
                motivation = "You're doing amazing! Keep up the great work!"
            elif percentage >= 60:
                performance_level = "good"
                motivation = "Good effort! With a bit more practice, you'll ace it!"
            else:
                performance_level = "needs improvement"
                motivation = "Don't give up! Every expert was once a beginner."
            
            feedback_prompt = f"""You are an encouraging AI tutor. A student just completed a {subject} quiz.

Performance: {performance_level.upper()}
Score: {score}/{total} ({percentage:.0f}%)

{motivation}

Questions they got wrong or skipped:
"""
            if wrong_questions:
                for ans in wrong_questions:
                    feedback_prompt += f"- Question: {ans['question']}\n  Correct Answer: {ans['correct_answer']}\n  Student Answer: {ans['your_answer']}\n"
            else:
                feedback_prompt += "None! They got all questions correct!\n"
            
            feedback_prompt += """
Provide a personalized response with:
1. A motivating opening (2-3 sentences) - be enthusiastic and positive
2. What they did well (specific praise)
3. Areas to improve (based on wrong answers)
4. 2-3 concrete study tips
5. An encouraging closing

Keep it warm, friendly, and inspiring. Use simple language. Make it feel personal, not robotic."""

            with st.spinner("Getting AI feedback..."):
                response = client.chat.completions.create(
                    messages=[{"role": "user", "content": feedback_prompt}],
                    model="llama-3.1-8b-instant",
                    temperature=0.7
                )
            
            st.markdown("#### Feedback to Improve:")
            st.markdown(response.choices[0].message.content)
            
            st.markdown("---")
            st.markdown("### Learning Prediction")
            
            if score >= 4:
                predicted = "Fast Learner"
            elif score >= 3:
                predicted = "Average Learner"
            else:
                predicted = "Needs More Practice"
            
            st.info(f"Based on your performance: **{predicted}**")
            
        except Exception as e:
            st.error(f"Error: {e}")
            st.info("Make sure your Groq API key is correct!")
    else:
        st.warning("Please enter your Groq API key in the sidebar to get AI feedback!")
    
    st.markdown("---")
    if st.button("Play Again", type="primary", use_container_width=True):
        st.session_state.started = False
        st.session_state.score = 0
        st.session_state.question_num = 0
        st.session_state.answers = []
        st.session_state.finished = False
        st.rerun()

# Quiz complete
