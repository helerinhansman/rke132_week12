import sqlite3

def get_search_by_publisher(publisher_name):
    with sqlite3.connect("db\TopGamesDB.db") as conn:
        cursor = conn.cursor()

        cursor.execute("""
            SELECT Game.name, Publisher.name
            FROM Game
            JOIN GamePublisher ON Game.id = GamePublisher.gameId
            JOIN Publisher ON Publisher.id = GamePublisher.publisherId
            WHERE LOWER(Publisher.name) = LOWER(?)
            ORDER BY Game.name;
            """, (publisher_name))
        
        return cursor.fetchall()
    
games = get_search_by_publisher("nintend")
    

for game in games:
    print(game) 




