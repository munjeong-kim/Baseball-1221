class Game:
    def guess(self, guessNumber):
        if guessNumber is None:
            raise TypeError("guessNumber cannot be None")

        if len(guessNumber) != 3:
            raise TypeError()