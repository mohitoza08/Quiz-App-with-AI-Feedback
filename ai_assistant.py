from groq import Groq

def get_ai_feedback(api_key, score, total, subject):
    """
    Get AI feedback using Groq API.
    Simple and easy to understand!
    """
    if not api_key:
        return "Please enter your Groq API key!"
    
    try:
        client = Groq(api_key=api_key)
        
        accuracy = (score / total) * 100
        
        prompt = f"""A student just completed a {subject} quiz.
They scored {score} out of {total} questions ({accuracy:.0f}%).

Give them:
1. A friendly congratulations or encouragement
2. One thing they did well
3. One thing to improve
4. A simple tip to get better

Keep it short and friendly!"""

        response = client.chat.completions.create(
            messages=[{"role": "user", "content": prompt}],
            model="llama-3.1-8b-instant",
            temperature=0.7,
            max_tokens=200
        )
        
        return response.choices[0].message.content
        
    except Exception as e:
        return f"Error: {str(e)}"


def get_ai_explanation(api_key, topic, subject):
    """
    Get simple explanation of a topic from AI.
    """
    if not api_key:
        return "Please enter your Groq API key!"
    
    try:
        client = Groq(api_key=api_key)
        
        prompt = f"""Explain this {subject} topic simply: {topic}

Keep it very simple and beginner friendly!
Use an example if possible."""

        response = client.chat.completions.create(
            messages=[{"role": "user", "content": prompt}],
            model="llama-3.1-8b-instant",
            temperature=0.7,
            max_tokens=300
        )
        
        return response.choices[0].message.content
        
    except Exception as e:
        return f"Error: {str(e)}"


def ask_ai_tutor(api_key, question, subject):
    """
    Ask the AI a question about the subject.
    """
    if not api_key:
        return "Please enter your Groq API key!"
    
    try:
        client = Groq(api_key=api_key)
        
        prompt = f"""You are a friendly {subject} tutor. Answer this question simply:

Question: {question}

Give a clear, simple answer!"""

        response = client.chat.completions.create(
            messages=[{"role": "user", "content": prompt}],
            model="llama-3.1-8b-instant",
            temperature=0.7,
            max_tokens=300
        )
        
        return response.choices[0].message.content
        
    except Exception as e:
        return f"Error: {str(e)}"
