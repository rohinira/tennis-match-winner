# Tennis Match Winner

This project determines the winner of a one-set tennis match from a point-by-point sequence.

Each point is represented by the player who won it:

```python
["A", "A", "B", "A", "B", "B", "A"]
```

The solution follows standard tennis rules for games, deuce/advantage, set scoring, and tiebreak.

## Problem Statement

Given an array containing only `"A"` and `"B"`, determine which player won the match.

Rules covered:

- Points progress as 0, 15, 30, 40, game.
- At 40-40, the game goes to deuce.
- From deuce, a player must win by two points to win the game.
- A player wins the set by winning at least 6 games with a 2-game advantage.
- At 6-6, a tiebreak is played.
- Tiebreak is first to 7 points with at least a 2-point advantage.
- The match consists of one set.

## Approach

The implementation uses a rule-based state approach.

The match is processed one point at a time. Internally, the code keeps track of:

- Current game points
- Games won by each player
- Whether the match has entered a tiebreak
- Tiebreak points, if applicable

I used numeric counters for points instead of directly storing display scores like 15, 30, 40, and Advantage. This keeps the logic simpler because the official tennis rule can be represented as:

> A player wins a normal game after at least 4 points and a 2-point lead.

This also naturally handles deuce and advantage scenarios.

## Project Structure

```text
tennis-match-winner/
│
├── tennis_match.py       # Main source code
├── test_tennis_match.py  # Unit tests
├── README.md             # Project documentation
├── requirements.txt      # Test dependency
├── sample_input.txt      # Sample point sequence
└── .gitignore
```

## How to Run

Clone the repository and run:

```bash
python tennis_match.py
```

Expected output for the provided sample:

```text
Winner: A
Games: 6-1
```

## How to Run Tests

Install dependencies:

```bash
pip install -r requirements.txt
```

Run tests:

```bash
pytest
```

## Example Usage

```python
from tennis_match import get_match_result

points = [
    "A", "A", "A", "A",
    "A", "A", "A", "A",
    "A", "A", "A", "A",
    "A", "A", "A", "A",
    "A", "A", "A", "A",
    "A", "A", "A", "A",
]

result = get_match_result(points)

print(result.winner)    # A
print(result.games)     # 6-0
print(result.tiebreak)  # None
```

## Validation and Error Handling

The code validates:

- `None` input
- Empty input
- Non-list input
- Invalid values other than `"A"` or `"B"`
- Numbers or other data types inside the list
- `None` values inside the list
- Incomplete match sequence

Invalid inputs raise a custom `TennisMatchError`.

## Sample Result

Normal set:

```python
MatchResult(winner='A', games='6-0', tiebreak=None)
```

Tiebreak set:

```python
MatchResult(winner='A', games='7-6', tiebreak='7-0')
```

## Complexity

Let `n` be the number of points in the input sequence.

- Time Complexity: `O(n)`
- Space Complexity: `O(1)`

The solution only keeps counters for the current game, set, and tiebreak.

## Design Decisions

This problem is deterministic, so a rule-based implementation is more appropriate than a machine learning model. A model may introduce uncertainty, whereas the scoring rules are fixed and must be followed exactly.

The code is separated into smaller functions for readability and testability:

- Input validation
- Game winner check
- Set winner check
- Tiebreak winner check
- Normal game point processing
- Tiebreak point processing

This structure makes it easier to extend the solution later, for example to support best-of-three or best-of-five sets.
