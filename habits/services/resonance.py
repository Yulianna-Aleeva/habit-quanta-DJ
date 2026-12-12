from habits.models import ResonanceStatus


def get_pair_resonance(first_done: bool, second_done: bool) -> str:
    if first_done and second_done:
        return ResonanceStatus.FULL
    if first_done or second_done:
        return ResonanceStatus.IN_PROGRESS
    return ResonanceStatus.WAITING
