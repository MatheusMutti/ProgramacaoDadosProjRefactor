import csv
from models.game import Game

def load_games_from_csv(filepath):
    games = []
    with open(filepath, newline='', encoding='UTF-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            games.append(Game(
                name=row.get('Name'),
                price=row.get('Price'),
                release_date=row.get('Release date'),
                tags=row.get('Tags'),
                categories=row.get('Categories'),
                developer=row.get('Developers'),
            ))
    return games