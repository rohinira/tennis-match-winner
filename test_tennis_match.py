"""Unit tests for tennis_match.py."""

import pytest

from tennis_match import TennisMatchError, get_match_result


def game(player: str):
    """Returns four straight points for a simple game win."""
    return [player, player, player, player]


def test_player_a_wins_set_6_0():
    points = game("A") * 6

    result = get_match_result(points)

    assert result.winner == "A"
    assert result.games == "6-0"
    assert result.tiebreak is None


def test_player_b_wins_set_6_0():
    points = game("B") * 6

    result = get_match_result(points)

    assert result.winner == "B"
    assert result.games == "0-6"
    assert result.tiebreak is None


def test_deuce_game_is_handled():
    deuce_game_for_a = ["A", "A", "A", "B", "B", "B", "A", "A"]
    points = deuce_game_for_a + (game("A") * 5)

    result = get_match_result(points)

    assert result.winner == "A"
    assert result.games == "6-0"


def test_player_a_wins_7_5_set():
    points = (game("A") * 5) + (game("B") * 5) + game("A") + game("A")

    result = get_match_result(points)

    assert result.winner == "A"
    assert result.games == "7-5"
    assert result.tiebreak is None


def test_tiebreak_is_handled():
    points = (game("A") * 6) + (game("B") * 6)
    points += ["A", "A", "A", "A", "A", "A", "A"]

    result = get_match_result(points)

    assert result.winner == "A"
    assert result.games == "7-6"
    assert result.tiebreak == "7-0"


def test_tiebreak_needs_two_point_lead():
    points = (game("A") * 6) + (game("B") * 6)
    points += ["A", "A", "A", "A", "A", "A"]
    points += ["B", "B", "B", "B", "B", "B"]
    points += ["A", "A"]

    result = get_match_result(points)

    assert result.winner == "A"
    assert result.games == "7-6"
    assert result.tiebreak == "8-6"


def test_lowercase_and_spaces_are_allowed():
    points = [" a ", "a", "A", "A"] * 6

    result = get_match_result(points)

    assert result.winner == "A"
    assert result.games == "6-0"


def test_none_input_raises_error():
    with pytest.raises(TennisMatchError):
        get_match_result(None)


def test_empty_input_raises_error():
    with pytest.raises(TennisMatchError):
        get_match_result([])


def test_invalid_player_raises_error():
    with pytest.raises(TennisMatchError):
        get_match_result(["A", "B", "C"])


def test_number_in_input_raises_error():
    with pytest.raises(TennisMatchError):
        get_match_result(["A", 1, "B"])


def test_incomplete_match_raises_error():
    with pytest.raises(TennisMatchError):
        get_match_result(["A", "A", "A"])
