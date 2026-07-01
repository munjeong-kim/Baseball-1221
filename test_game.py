import pytest

from game import Game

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
    result = game.guess('123')

    assert result is not None
    assert result.solved == True
    assert result.balls == 0
    assert result.strikes == 3


def test_return_solved_result_if_unmatched(game):
    game.question = '123'
    result = game.guess('456')

    assert result is not None
    assert result.solved == False
    assert result.balls == 0
    assert result.strikes == 0