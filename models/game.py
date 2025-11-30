class Game:
    def __init__(self, name, price, release_date, tags, categories, developer):
        self.name = name
        self.price = float(price)
        self.release_date = release_date
        self.tags = tags.split(',')
        self.categories = categories.split(',')
        self.developer = developer
