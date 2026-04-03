def compare_phonemes(expected, spoken):
    expected_set = set(expected)
    spoken_set = set(spoken)

    return {
        "present": list(spoken_set),
        "missing": list(expected_set - spoken_set)
    }
