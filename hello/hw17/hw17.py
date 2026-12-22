from random import randint


N_POINTS = 100_000_000_000
MIN_BRAKING_POINT = 1
MAX_BRAKING_POINT = N_POINTS
__breaking_point = randint(MIN_BRAKING_POINT, MAX_BRAKING_POINT)


def access_point(point: int) -> None:
    if point >= __breaking_point:
        raise ValueError("point is out of access")


def get_breaking_point() -> int:
    lower_point = MIN_BRAKING_POINT - 1
    upper_point = MAX_BRAKING_POINT

    while upper_point - lower_point > 1:
        point = (lower_point + upper_point) // 2
        try:
            access_point(point)
            lower_point = point
        except ValueError:
            upper_point = point

    return upper_point
