def is_exit_keyword(text):
    keywords = ["exit", "quit", "bye", "thank you"]
    return any(word in text.lower() for word in keywords)
