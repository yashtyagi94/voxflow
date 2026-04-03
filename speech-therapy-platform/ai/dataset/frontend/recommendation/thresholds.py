def get_threshold(user_level="beginner"):
    if user_level == "beginner":
        return 0.75
    elif user_level == "intermediate":
        return 0.7
    else:
        return 0.65