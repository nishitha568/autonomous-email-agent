def classify_email(text):
    if "meeting" in text.lower():
        return "Meeting"

    elif "job" in text.lower():
        return "Work"

    else:
        return "General"