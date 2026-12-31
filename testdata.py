import settings
from pathfinder_library.database.db import create_tables
from pathfinder_library.database.player_repository import add_player, get_all_players
from pathfinder_library.database.character_repository import add_character


def main():
    create_tables(settings.db_path)
    if len(get_all_players(settings.db_path)) > 0:
        print("The database already contains data.")
    else:
        add_player(settings.db_path, "Hubbe", "Krodz")
        add_player(settings.db_path, "Japper", "Zarth")
        add_character(settings.db_path, "Fern", "Leshy", "Leaf Leshy", "Herbalist", "Druid", 3, 0, 2, 2, 0, 4, 1, 19, 38, 1)
        add_character(settings.db_path, "Borin", "Dwarf", "Rock Dwarf", "Warrior", "Fighter", 5, 4, 1, 3, 0, 2, -1, 23, 73, 2)
        add_character(settings.db_path, "Lyra", "Elf", "Cavern Elf", "Scholar", "Wizard", 1, 0, 3, 1, 4, 1, 0, 16, 13, 1)
        print("Test data added.")


if __name__ == "__main__":
    main()