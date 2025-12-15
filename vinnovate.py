def longest_proper_binge(episodes):
    if not episodes:
        return []

    episode_set = set(episodes)
    longest_sequence = []

    for episode in episode_set:
        # start only if it's the beginning of a sequence
        if episode - 1 not in episode_set:
            current = episode
            current_sequence = [current]

            while current + 1 in episode_set:
                current += 1
                current_sequence.append(current)

            if len(current_sequence) > len(longest_sequence):
                longest_sequence = current_sequence

    return longest_sequence


# ---------- TEST CASES ----------
test_cases = [
    [100, 4, 200, 1, 3, 2, 5],
    [10, 5, 12, 3, 55, 11, 4],
    [1, 2, 3, 4, 5],
    [7, 7, 7, 7],
    [20, 1, 2, 3, 9, 10, 11],
    [50, 49, 48, 47],
    [5],
    [],
    [1, 3, 5, 7, 9],
    [8, 6, 7, 5, 3, 4, 2, 1]
]

for i, case in enumerate(test_cases, 1):
    print(f"Test Case {i}: {case}")
    print("Longest Proper Binge:", longest_proper_binge(case))
    print("-" * 50)