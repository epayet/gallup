from typing import List


def get_distance(strengths1: List[str], strengths2: List[str]) -> int:
    total_distance = 0

    for i, strength1 in enumerate(strengths1):
        right_distance = _get_distance(strength1, strengths2[i:])
        left_distance = _get_distance(strength1, reversed(strengths2[0:i+1]))
        distance = max(left_distance, right_distance)
        if distance < 0:
            raise ValueError("not supposed to be -1 mate")
        total_distance += distance

    return total_distance


def _get_distance(strength, strengths):
    i = 0
    for st in strengths:
        if st == strength:
            return i
        i += 1
    return -1
