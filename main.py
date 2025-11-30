from utils.csv_loader import load_games_from_csv
from analytics.game_analytics import GameAnalytics

if __name__ == "__main__":
    games = load_games_from_csv('./steam_games.csv')
    resultado = GameAnalytics.percentual_jogos_gratuitos(games)
    print(resultado)