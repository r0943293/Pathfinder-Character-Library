import sqlite3
from pathfinder_library.database.player_repository import add_player, get_all_players
from pathfinder_library.database.character_repository import add_character, get_all_characters


def show_players(db_path):
    for player in get_all_players(db_path):
        print(player)


def create_player(db_path):
    name = input("Name: ")
    discord = input("Discord: ")
    add_player(db_path, name, discord)
    print("Player added.")


def show_characters(db_path):
    for character in get_all_characters(db_path):
        print(f"{character.character_id}. {character}")


def create_character(db_path):
    name = input("Name: ")
    ancestry = input("Ancestry: ")
    heritage = input("Heritage: ")
    background = input("Background: ")
    character_class = input("Class: ")
    level = int(input("Level (1 to 20): "))
    strength = int(input("Strength (-1 to 5): "))
    dexterity = int(input("Dexterity (-1 to 5): "))
    constitution = int(input("Constitution (-1 to 5): "))
    intelligence = int(input("Intelligence (-1 to 5): "))
    wisdom = int(input("Wisdom (-1 to 5): "))
    charisma = int(input("Charisma (-1 to 5): "))
    armor_class = int(input("Armor class: "))
    max_hp = int(input("Max HP: "))
    show_players(db_path)
    player_id = int(input("Player id: "))
    add_character(db_path, name, ancestry, heritage, background, character_class, level, strength, dexterity, constitution, intelligence, wisdom, charisma, armor_class, max_hp, player_id)
    print("Character added.")


def show_menu(db_path):
    choice = ""
    while choice != "0":
        print()
        print("=== Pathfinder Character Library ===")
        print("1. Show players")
        print("2. Add player")
        print("3. Show characters")
        print("4. Add character")
        print("5. Edit character")
        print("6. Export characters to CSV")
        print("0. Exit")
        choice = input("Choose an option: ")

        try:
            if choice == "1":
                show_players(db_path)
            elif choice == "2":
                create_player(db_path)
            elif choice == "3":
                show_characters(db_path)
            elif choice == "4":
                create_character(db_path)
            elif choice == "5":
                print("Not available yet.")
            elif choice == "6":
                print("Not available yet.")
            elif choice == "0":
                print("Goodbye!")
            else:
                print("Invalid option.")
        except ValueError:
            print("Invalid input: please enter a whole number.")
        except sqlite3.IntegrityError as error:
            print(f"Not saved: {error}")