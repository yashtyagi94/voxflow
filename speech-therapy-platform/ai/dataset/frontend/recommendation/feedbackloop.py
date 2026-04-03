def update_threshold(old_threshold, improvement):
    if improvement > 0.1:
        return old_threshold - 0.05
    return old_threshold