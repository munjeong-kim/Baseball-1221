import pytest

from game import Game
from game_result import GameResult


@pytest.fixture
def game():
    return Game()

def assert_illegal_argument(game, guessNumber):
    with pytest.raises(TypeError):
        game.guess(guessNumber)

@pytest.mark.parametrize("input", [None, "12", "1234", "12k", "121"])
def test_exception_when_invalid_input(game, input):
    assert_illegal_argument(game, input)

def test_return_solved_result_if_matched(game):
    game.question = '123'
    assert_matched_number(game.guess('123'), solved=True, strikes=3, balls=0)


def test_return_solved_result_if_unmatched(game):
    game.question = '123'
    assert_matched_number(game.guess('456'), solved=False, strikes=0, balls=0)

def assert_matched_number(result: GameResult | None, solved, strikes, balls):
    assert result is not None
    assert result.solved == solved
    assert result.balls == balls
    assert result.strikes == strikes


def test_return_solved_result_if_2_strikes_0_balls(game):
    game.question = '123'
    assert_matched_number(game.guess('127'), solved=False, strikes=2, balls=0)


def test_return_solved_result_if_1_strikes_2_balls(game):
    game.question = '123'
    assert_matched_number(game.guess('132'), solved=False, strikes=1, balls=2)
