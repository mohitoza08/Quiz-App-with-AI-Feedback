import random

def predict_learning_speed(score, total_questions, avg_time):
    """
    Simple prediction based on score and time.
    Like beginner code - just simple if/else rules!
    """
    accuracy = (score / total_questions) * 100
    
    if accuracy >= 80 and avg_time < 10:
        return "Fast Learner"
    elif accuracy >= 60 and avg_time < 15:
        return "Average Learner"
    elif accuracy < 40:
        return "Slow Learner"
    elif avg_time < 8 and accuracy < 60:
        return "Quick but Needs Practice"
    else:
        return "Average Learner"


def get_simple_feedback(score, total, subject):
    """
    Simple feedback based on score only.
    No complex ML - just simple logic!
    """
    accuracy = (score / total) * 100
    
    if accuracy >= 80:
        return f"Excellent! You scored {score}/{total} ({accuracy:.0f}%) in {subject}! You really know your stuff!"
    elif accuracy >= 60:
        return f"Good job! You scored {score}/{total} ({accuracy:.0f}%) in {subject}. Keep it up!"
    elif accuracy >= 40:
        return f"Nice effort! You scored {score}/{total} ({accuracy:.0f}%) in {subject}. Keep practicing!"
    else:
        return f"Don't give up! You scored {score}/{total} ({accuracy:.0f}%) in {subject}. Try reviewing the basics!"


def get_improvement_tips(subject, wrong_topics):
    """
    Get simple tips based on what student got wrong.
    """
    tips = {
        "Python": [
            "Practice Python syntax daily",
            "Try coding exercises on HackerRank",
            "Read Python documentation"
        ],
        "Math": [
            "Practice calculations daily",
            "Use math games to improve",
            "Review formulas regularly"
        ],
        "Science": [
            "Watch science videos",
            "Read about science experiments",
            "Study with flashcards"
        ]
    }
    
    return tips.get(subject, ["Keep practicing!", "Review your notes", "Ask for help"])


def analyze_student(score, total_questions, avg_time, subject):
    """
    Simple analysis - just combines prediction and feedback.
    """
    accuracy = (score / total_questions) * 100
    prediction = predict_learning_speed(score, total_questions, avg_time)
    feedback = get_simple_feedback(score, total_questions, subject)
    
    return {
        "score": score,
        "total": total_questions,
        "accuracy": accuracy,
        "prediction": prediction,
        "feedback": feedback
    }
