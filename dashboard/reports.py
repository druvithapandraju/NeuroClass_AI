import random

def get_report():
    return {
        "students": 30,
        "avg_attention": random.randint(60, 95),
        "dominant_emotion": random.choice(["Happy", "Neutral", "Focused", "Confused"])
    }


def get_live_status():
    return {
        "attention": random.randint(50, 100),
        "emotion": random.choice(["Happy", "Neutral", "Focused", "Sleepy"])
    }