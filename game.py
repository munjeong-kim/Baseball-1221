from game_result import GameResult


class Game:
    def __init__(self):
        self._question = ''

    @property
    def question(self):
        raise AttributeError("읽을 수 없는 속성입니다.")

    @question.setter
    def question(self, question):
        self._question = question

    def guess(self, guess_number) -> GameResult | None:
        self._check_illegal_input(guess_number)

        if guess_number == self._question:
            return GameResult(True, 3, 0)

        strikes = 0
        if self._question[0] == guess_number[0]:
            strikes += 1
        if self._question[1] == guess_number[1]:
            strikes += 1
        if self._question[2] == guess_number[2]:
            strikes += 1

        return GameResult(False, strikes, 0)

    def _check_illegal_input(self, guess_number):
        if guess_number is None:
            raise TypeError("입력이 None입니다.")

        if len(guess_number) != 3:
            raise TypeError("입력은 3자리여야 합니다.")

        for number in guess_number:
            if not ord('0') <= ord(number) <= ord('9'):
                raise TypeError("입력은 숫자여야 합니다.")

        if self._isDuplicated(guess_number):
            raise TypeError("중복된 숫자가 있습니다.")

    def _isDuplicated(self, guess_number):
        if guess_number[0] == guess_number[1] \
                or guess_number[1] == guess_number[2] \
                or guess_number[2] == guess_number[0]:
            return True
        return False