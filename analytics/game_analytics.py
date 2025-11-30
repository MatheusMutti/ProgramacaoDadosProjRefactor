class GameAnalytics:
    @staticmethod
    def percentual_jogos_gratuitos(games):
        free = [g for g in games if g.price == 0.0]
        paid = [g for g in games if g.price > 0.0]
        total = len(games)
        return {
            'total': total,
            'free': len(free),
            'paid': len(paid),
            'percentual_free': (len(free) / total) * 100 if total else 0
        }