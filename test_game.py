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


