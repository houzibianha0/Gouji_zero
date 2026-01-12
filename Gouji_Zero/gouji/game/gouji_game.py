from gouji.game.deck import Deck
from gouji.game.player import Player
from gouji.game.judger import Judger

class GoujiGame:
    def __init__(self, np_random=None):
        self.np_random = np_random
        self.players = [Player(i, np_random) for i in range(6)]
        self.judger = Judger()

    def init_game(self):
        self.deck = Deck(self.np_random)
        hands = self.deck.deal()
        for i, hand in enumerate(hands): self.players[i].hand = hand
        self.current_player = 0
        self.last_move =
        self.last_move_player = -1
        return {'player_id': 0, 'hand': hands}

    def step(self, action):
        p = self.players[self.current_player]
        if not self.judger.check_legal(p.hand, action, self.last_move):
            raise ValueError("Illegal Move")

        if action:
            for c in action: p.hand.remove(c)
            self.last_move = action
            self.last_move_player = self.current_player

        # 简单的一圈Pass判断：如果下一个人是上次出牌的人，清空last_move
        next_p = (self.current_player + 1) % 6
        if next_p == self.last_move_player:
            self.last_move =

        is_over = (len(p.hand) == 0)
        self.current_player = next_p
        return {}, is_over