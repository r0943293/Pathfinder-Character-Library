from pathfinder_library.database.db import create_tables
from pathfinder_library.database.player_repository import add_player,get_all_players
from pathfinder_library.database.character_repository import add_character,get_all_characters

def main():
    create_tables("pathfinder.db")
    #add_player("pathfinder.db", "Hubbe", "Krides")
    #add_player("pathfinder.db", "iebe", "iebeke")
    #add_player("pathfinder.db", "Jasper", "Zorth")
    
    #add_character("pathfinder.db", "Bramble", "Leshy", "Mushroom", "Medic", "Druid", 9, 0, 2, 2, 0, 4, 4, 26, 98, 1)
    
    
    for player in get_all_players("pathfinder.db"):
        print(player)
    for character in get_all_characters('pathfinder.db'):
        print(character)

if __name__ == "__main__":
    main()