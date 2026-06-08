
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import pytest
from laboratory import Laboratory
from jaw_slime import JawSlime
from void_slime import VoidSlime


def test_lab_name_stored(laboratory):
    assert laboratory.lab_name == "Test Lab"


def test_starts_empty(laboratory):
    # lab should have no experiments at the start
    assert len(laboratory.experiments) == 0


def test_invalid_lab_name_defaults():
    lab = Laboratory(123)
    assert lab.lab_name == "Unknown Lab"


def test_create_jaw_slime_adds_to_lab(laboratory):
    # creating a jaw slime should add it to experiments
    s = laboratory.create_jaw_slime("Biter", 3.0, 7.0, 3.5, True)
    assert s.slime_id in laboratory.experiments


def test_create_void_slime_adds_to_lab(laboratory):
    # creating a void slime should add it to experiments
    s = laboratory.create_void_slime("Voidus", 4.0, 2.5, True, 5.0, 3.0)
    assert s.slime_id in laboratory.experiments


def test_create_jaw_slime_returns_jaw_type(laboratory):
    s = laboratory.create_jaw_slime("Biter", 3.0, 7.0, 3.5, True)
    assert isinstance(s, JawSlime)


def test_create_void_slime_returns_void_type(laboratory):
    s = laboratory.create_void_slime("Voidus", 4.0, 2.5, True, 5.0, 3.0)
    assert isinstance(s, VoidSlime)


def test_two_slimes_have_different_ids(laboratory):
    s1 = laboratory.create_jaw_slime("A", 1.0, 1.0, 1.0, True)
    s2 = laboratory.create_jaw_slime("B", 1.0, 1.0, 1.0, True)
    assert s1.slime_id != s2.slime_id


def test_str_contains_lab_name(laboratory):
    assert "Test Lab" in str(laboratory)


def test_str_empty_lab(laboratory):
    assert "no experiments" in str(laboratory)


def test_str_shows_slimes(laboratory):
    # str should list slimes after they are created
    s = laboratory.create_jaw_slime("Biter", 3.0, 7.0, 3.5, True)
    assert "Biter" in str(laboratory)


def test_explode_removes_both_slimes(laboratory, monkeypatch):
    import random
    s1 = laboratory.create_jaw_slime("A", 1.0, 1.0, 1.0, True)
    s2 = laboratory.create_jaw_slime("B", 1.0, 1.0, 1.0, True)
    # force explosion by setting volatility high and roll low
    monkeypatch.setattr(s1, "_volatility", 10.0)
    monkeypatch.setattr(s2, "_volatility", 10.0)
    monkeypatch.setattr(random, "random", lambda: 0.0)
    laboratory.interact(s1.slime_id, s2.slime_id)
    assert s1.slime_id not in laboratory.experiments
    assert s2.slime_id not in laboratory.experiments


def test_replication_adds_new_slime(laboratory, monkeypatch):
    import random
    s1 = laboratory.create_jaw_slime("A", 1.0, 1.0, 1.0, True)
    s2 = laboratory.create_jaw_slime("B", 1.0, 1.0, 1.0, True)
    # force replication by setting volatility low and roll high
    monkeypatch.setattr(s1, "_volatility", 0.0)
    monkeypatch.setattr(s2, "_volatility", 0.0)
    monkeypatch.setattr(random, "random", lambda: 1.0)
    count_before = len(laboratory.experiments)
    laboratory.interact(s1.slime_id, s2.slime_id)
    assert len(laboratory.experiments) == count_before + 1


def test_interact_missing_slime_prints(laboratory, capsys):
    # interacting with a missing slime should print an error
    laboratory.interact("999", "888")
    captured = capsys.readouterr()
    assert "not found" in captured.out