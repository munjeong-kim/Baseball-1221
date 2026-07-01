from game_result import GameResult


class Game:
    def __init__(self):
        self._question = ''
        self._len = 3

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

        strikes = self.check_strikes(guess_number)

        balls = 0
        if guess_number[0] == self._question[1] \
            or guess_number[0] == self._question[2]:
            balls += 1

        if guess_number[1] == self._question[0] \
            or guess_number[1] == self._question[2]:
            balls += 1

        if guess_number[2] == self._question[0] \
            or guess_number[2] == self._question[1]:
            balls += 1

        return GameResult(False, strikes, balls)

    def check_strikes(self, guess_number) -> int:
        strikes = 0
        for i in range(self._len):
            if self._question[i] == guess_number[i]:
                strikes += 1
        return strikes

    def _check_illegal_input(self, guess_number):
        if guess_number is None:
            raise TypeError("입력이 None입니다.")

        if len(guess_number) != self._len:
            raise TypeError(f"입력은 {self._len}자리여야 합니다.")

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