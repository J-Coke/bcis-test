from bcis_exercise.survey_simulation import parse_timers, simulate_surveys

def test_parse_timers():
    parsed_timers = parse_timers("3,5,4,3,2")
    assert parsed_timers == [3,5,4,3,2]

def test_example_after_1_days():
    assert simulate_surveys([2, 4, 3, 1, 3], 1) == 5

def test_example_after_2_days():
    assert simulate_surveys([2, 4, 3, 1, 3], 2) == 6

def test_example_after_18_days():
    assert simulate_surveys([2, 4, 3, 1, 3], 18) == 21


def test_example_after_80_days():
    assert simulate_surveys([2, 4, 3, 1, 3], 80) == 2773