from eligibility import is_adult


def test_age_18_is_adult() -> None:
    assert is_adult(18)
