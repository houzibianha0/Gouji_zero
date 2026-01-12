from gouji.game.card import GoujiCard
class Judger:
    def check_legal(self, hand, action, last_move):
        if not action: return True # 允许 Pass
        # 检查手牌是否存在
        if not set(action).issubset(set(hand)): return False
        # 如果是首出，合法
        if not last_move: return True
        # 简化逻辑：必须张数相同，且Rank更大（Day 1仅测单张）
        if len(action)!= len(last_move): return False
        return GoujiCard.get_rank_int(action) > GoujiCard.get_rank_int(last_move)