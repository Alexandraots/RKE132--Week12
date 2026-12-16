import sqlite3

def search_games_by_publisher(publisher_name):

    with sqlite3.connect("db/TopGamesDB.db") as connection:
        cursor = connection.cursor()

        publisher_lower = publisher_name.lower()
        cursor.execute("""
            SELECT Game.name, Publisher.name
            FROM Game
            JOIN GamePublisher ON Game.id = GamePublisher.gameId
            JOIN Publisher ON Publisher.id = GamePublisher.publisherId
            WHERE LOWER(Publisher.name) LIKE ?
            ORDER BY Game.name;
        """, (publisher_lower,))

    return cursor.fetchall()

games = search_games_by_publisher("Nintendo")

for game in games:
    print(game)