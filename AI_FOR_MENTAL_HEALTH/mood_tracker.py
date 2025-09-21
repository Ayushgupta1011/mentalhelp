# mood_tracker.py

def mood_response(mood):
    mood = mood.lower()
    if mood in ["sad", "anxious", "stressed"]:
        return "I'm here for you. Want a breathing exercise or a motivational quote?"
    elif mood == "happy":
        return "That's awesome! Keep the good vibes going."
    else:
        return "Thanks for sharing. It's okay to feel 'just okay' too."
