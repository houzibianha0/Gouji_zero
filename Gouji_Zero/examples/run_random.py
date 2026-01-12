import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
import numpy as np
from gouji.game.gouji_game import GoujiGame
from gouji.game.card import GoujiCard

rng = np.random.RandomState(42)
game = GoujiGame(np_random=rng)
game.init_game()

for i in range(1000):
    curr = game.current_player
    p = game.players[curr]
    # 傻瓜策略：如果有比上家大的单张就出，否则Pass
    action =
    if not game.last_move:
        action = [p.hand] if p.hand else
    else:
        target = GoujiCard.get_rank_int(game.last_move)
        for c in p.hand:
            if GoujiCard.get_rank_int(c) > target:
                action = [c]; break

    print(f"Turn {i}: Player {curr} plays {[GoujiCard.int_to_str(x) for x in action]}")
    _, done = game.step(action)
    if done:
        print(f"Game Over! Winner: {curr}")
        break