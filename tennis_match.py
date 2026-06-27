"""
Tennis Match Winner

Determines the winner of a one-set tennis match from a sequence of points
won by Player A or Player B, using standard tennis scoring rules.
"""

from dataclasses import dataclass
from typing import List, Optional


GAME_WIN_POINTS = 4
SET_WIN_GAMES = 6
TIEBREAK_TRIGGER_GAMES = 6
TIEBREAK_WIN_POINTS = 7
MIN_LEAD = 2
VALID_PLAYERS = {"A", "B"}


class TennisMatchError(Exception):
    """Raised when the input sequence or match state is invalid."""


@dataclass(frozen=True)
class MatchResult:
    """
    Represents the final result of a one-set tennis match.

    Attributes:
        winner: Match winner, either "A" or "B".
        games: Final set score in games, for example "6-4" or "7-6".
        tiebreak: Final tiebreak score if applicable, otherwise None.
    """

    winner: str
    games: str
    tiebreak: Optional[str] = None


@dataclass
class MatchState:
    """
    Tracks the current state of the tennis match while processing points.
    """

    player_a_games: int = 0
    player_b_games: int = 0
    player_a_points: int = 0
    player_b_points: int = 0
    player_a_tiebreak_points: int = 0
    player_b_tiebreak_points: int = 0
    is_tiebreak: bool = False


def validate_input(points: List[str]) -> None:
    """
    Validates the input point sequence.

    Args:
        points: List of point winners. Each value must be "A" or "B".

    Raises:
        TennisMatchError: If the input is None, empty, not a list,
        or contains invalid values.
    """

    if points is None:
        raise TennisMatchError("Input cannot be None.")

    if not isinstance(points, list):
        raise TennisMatchError("Input must be a list of point winners.")

    if not points:
        raise TennisMatchError("Input list cannot be empty.")

    for index, point in enumerate(points):
        if point is None:
            raise TennisMatchError(f"Point at index {index} cannot be None.")

        if not isinstance(point, str):
            raise TennisMatchError(
                f"Invalid value at index {index}. Expected 'A' or 'B'."
            )

        normalized_point = point.strip().upper()

        if normalized_point not in VALID_PLAYERS:
            raise TennisMatchError(
                f"Invalid player '{point}' at index {index}. Only 'A' and 'B' are allowed."
            )


def normalize_player(point: str) -> str:
    """
    Normalizes a point winner value.

    Args:
        point: Raw point winner value.

    Returns:
        Uppercase player value, either "A" or "B".
    """

    return point.strip().upper()


def check_game_winner(player_a_points: int, player_b_points: int) -> Optional[str]:
    """
    Checks whether the current game has a winner.

    A player wins a game by winning at least four points and having
    a two-point advantage. This naturally handles deuce and advantage.

    Args:
        player_a_points: Points won by Player A in the current game.
        player_b_points: Points won by Player B in the current game.

    Returns:
        "A" if Player A won the game, "B" if Player B won the game,
        otherwise None.
    """

    if player_a_points >= GAME_WIN_POINTS and player_a_points - player_b_points >= MIN_LEAD:
        return "A"

    if player_b_points >= GAME_WIN_POINTS and player_b_points - player_a_points >= MIN_LEAD:
        return "B"

    return None


def check_set_winner(player_a_games: int, player_b_games: int) -> Optional[str]:
    """
    Checks whether the set has a winner before tiebreak.

    A player wins the set by reaching at least six games with a two-game lead.

    Args:
        player_a_games: Games won by Player A.
        player_b_games: Games won by Player B.

    Returns:
        "A" if Player A won the set, "B" if Player B won the set,
        otherwise None.
    """

    if player_a_games >= SET_WIN_GAMES and player_a_games - player_b_games >= MIN_LEAD:
        return "A"

    if player_b_games >= SET_WIN_GAMES and player_b_games - player_a_games >= MIN_LEAD:
        return "B"

    return None


def check_tiebreak_winner(player_a_points: int, player_b_points: int) -> Optional[str]:
    """
    Checks whether the tiebreak has a winner.

    A player wins the tiebreak by reaching at least seven points with
    a two-point advantage.

    Args:
        player_a_points: Tiebreak points won by Player A.
        player_b_points: Tiebreak points won by Player B.

    Returns:
        "A" if Player A won the tiebreak, "B" if Player B won the tiebreak,
        otherwise None.
    """

    if player_a_points >= TIEBREAK_WIN_POINTS and player_a_points - player_b_points >= MIN_LEAD:
        return "A"

    if player_b_points >= TIEBREAK_WIN_POINTS and player_b_points - player_a_points >= MIN_LEAD:
        return "B"

    return None


def process_normal_game_point(state: MatchState, point_winner: str) -> Optional[MatchResult]:
    """
    Processes a point during a normal game.

    Args:
        state: Current match state.
        point_winner: Player who won the point.

    Returns:
        MatchResult if the set is completed, otherwise None.
    """

    if point_winner == "A":
        state.player_a_points += 1
    else:
        state.player_b_points += 1

    game_winner = check_game_winner(state.player_a_points, state.player_b_points)

    if game_winner is None:
        return None

    if game_winner == "A":
        state.player_a_games += 1
    else:
        state.player_b_games += 1

    state.player_a_points = 0
    state.player_b_points = 0

    if (
        state.player_a_games == TIEBREAK_TRIGGER_GAMES
        and state.player_b_games == TIEBREAK_TRIGGER_GAMES
    ):
        state.is_tiebreak = True
        return None

    set_winner = check_set_winner(state.player_a_games, state.player_b_games)

    if set_winner:
        return MatchResult(
            winner=set_winner,
            games=f"{state.player_a_games}-{state.player_b_games}",
            tiebreak=None,
        )

    return None


def process_tiebreak_point(state: MatchState, point_winner: str) -> Optional[MatchResult]:
    """
    Processes a point during the tiebreak.

    Args:
        state: Current match state.
        point_winner: Player who won the tiebreak point.

    Returns:
        MatchResult if the tiebreak and set are completed, otherwise None.
    """

    if point_winner == "A":
        state.player_a_tiebreak_points += 1
    else:
        state.player_b_tiebreak_points += 1

    tiebreak_winner = check_tiebreak_winner(
        state.player_a_tiebreak_points,
        state.player_b_tiebreak_points,
    )

    if tiebreak_winner is None:
        return None

    if tiebreak_winner == "A":
        state.player_a_games += 1
    else:
        state.player_b_games += 1

    return MatchResult(
        winner=tiebreak_winner,
        games=f"{state.player_a_games}-{state.player_b_games}",
        tiebreak=f"{state.player_a_tiebreak_points}-{state.player_b_tiebreak_points}",
    )


def get_match_result(points: List[str]) -> MatchResult:
    """
    Determines the winner of a one-set tennis match.

    Args:
        points: Sequence of point winners. Each item must be "A" or "B".

    Returns:
        MatchResult containing winner, final games score, and optional tiebreak score.

    Raises:
        TennisMatchError: If input is invalid or the sequence ends before
        a valid match winner is found.
    """

    validate_input(points)
    state = MatchState()

    for point in points:
        point_winner = normalize_player(point)

        if state.is_tiebreak:
            result = process_tiebreak_point(state, point_winner)
        else:
            result = process_normal_game_point(state, point_winner)

        if result:
            return result

    raise TennisMatchError("Input ended before the match reached a valid completion.")


def main() -> None:
    """Runs the script with a sample point sequence."""

    sample_points = [
        "A", "A", "A", "A",
        "B", "B", "B", "B",
        "A", "A", "A", "A",
        "A", "A", "A", "A",
        "A", "A", "A", "A",
        "A", "A", "A", "A",
        "A", "A", "A", "A",
    ]

    try:
        result = get_match_result(sample_points)
        print(f"Winner: {result.winner}")
        print(f"Games: {result.games}")

        if result.tiebreak:
            print(f"Tiebreak: {result.tiebreak}")

    except TennisMatchError as error:
        print(f"Validation Error: {error}")


if __name__ == "__main__":
    main()
