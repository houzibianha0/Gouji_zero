import numpy as np
class Deck:
    def __init__(self, np_random):
        self.np_random = np_random
        self.cards = list(range(216)) # 0-215

    def deal(self):
        self.np_random.shuffle(self.cards)
        # 切片发牌，每人36张
        return [sorted(self.cards[i*36 : (i+1)*36]) for i in range(6)]