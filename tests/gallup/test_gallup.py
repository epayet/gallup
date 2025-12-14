from gallup import gallup
from gallup.constants import STRENGTHS


def test_get_distance_none():
    st1 = list(STRENGTHS.keys())
    st2 = list(STRENGTHS.keys())
    assert gallup.get_distance(st1, st2) == 0


def test_get_distance_2():
    st1 = ["Activator", "Adaptability"]
    st2 = ["Adaptability", "Activator"]
    assert gallup.get_distance(st1, st2) == 2


def test_get_distance_4():
    st1 = ["Achiever", "Activator", "Adaptability"]
    st2 = ["Adaptability", "Activator", "Achiever"]
    assert gallup.get_distance(st1, st2) == 4


def test_get_distance_8():
    st1 = ["Achiever", "Activator", "Analytical", "Adaptability"]
    st2 = ["Adaptability", "Analytical", "Activator", "Achiever"]
    assert gallup.get_distance(st1, st2) == 8
