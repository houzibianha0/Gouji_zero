class GoujiCard:
    # 映射表：0-12对应3-2，13小王，14大王
    info = {
        0: '3', 1: '4', 2: '5', 3: '6', 4: '7', 5: '8', 6: '9', 7: '10',
        8: 'J', 9: 'Q', 10: 'K', 11: 'A', 12: '2', 13: 'BJ', 14: 'RJ'
    }
    suits = ['♠', '♥', '♣', '♦']

    @staticmethod
    def get_rank_int(card_id):
        if card_id < 208: return card_id // 16
        elif card_id < 212: return 13
        else: return 14

    @staticmethod
    def int_to_str(card_id):
        rank = GoujiCard.get_rank_int(card_id)
        if rank >= 13: return GoujiCard.info[rank]
        suit = (card_id % 16) // 4 if card_id < 208 else 4
        return f"{GoujiCard.suits[suit]}{GoujiCard.info[rank]}"