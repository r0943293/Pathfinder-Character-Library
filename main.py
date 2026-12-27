from pathfinder_library.database.db import create_tables
from pathfinder_library.database.player_repository import add_player
from pathfinder_library.database.character_repository import add_character

def main():
    create_tables("pathfinder.db")
    add_player("pathfinder.db", "Hubbe", "Krides")
    add_character("pathfinder.db", "Bramble", "Leshy", "Mushroom", "Medic", "Druid", 9, 0, 2, 2, 0, 4, 4, 26, 98, 1)
    

if __name__ == "__main__":
    main()