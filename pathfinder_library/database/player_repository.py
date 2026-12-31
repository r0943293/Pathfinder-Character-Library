import sqlite3
from pathfinder_library.models.player import Player
def add_player(db_path, name, discord):
    connection = sqlite3.connect(db_path)
    try:
        connection.execute("INSERT INTO player(name, discord) VALUES (?, ?)", (name, discord))
        connection.commit()
    finally:
        connection.close()
   
   
def get_all_players(db_path):
    connection = sqlite3.connect(db_path)
    rows = connection.execute("SELECT id, name, discord FROM player").fetchall()
    connection.close()

    players = []
    for row in rows:
        players.append(Player(row[0], row[1], row[2]))
    return players