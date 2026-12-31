import sqlite3
from pathfinder_library.database.player_repository import add_player, get_all_players, get_player_name
from pathfinder_library.database.character_repository import add_character, get_all_characters, get_character_by_id, update_character
from pathfinder_library.export import export_characters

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
    
def show_character_details(db_path):
    show_characters(db_path)
    character_id = ask_number("Character id: ")
    character = get_character_by_id(db_path, character_id)
    if character is None:
        print("Character not found.")
    else:
        print(f"Name: {character.name}")
        print(f"Ancestry: {character.ancestry}")
        print(f"Heritage: {character.heritage}")
        print(f"Background: {character.background}")
        print(f"Class: {character.character_class}")
        print(f"Level: {character.level}")
        print(f"Strength: {character.strength}")
        print(f"Dexterity: {character.dexterity}")
        print(f"Constitution: {character.constitution}")
        print(f"Intelligence: {character.intelligence}")
        print(f"Wisdom: {character.wisdom}")
        print(f"Charisma: {character.charisma}")
        print(f"Armor class: {character.armor_class}")
        print(f"Max HP: {character.max_hp}")
        print(f"Player: {get_player_name(db_path, character.player_id)} (id {character.player_id})")


def create_character(db_path):
    name = input("Name: ")
    ancestry = input("Ancestry: ")
    heritage = input("Heritage: ")
    background = input("Background: ")
    character_class = input("Class: ")
    level = ask_number("Level (1 to 20): ")
    strength = ask_number("Strength (-1 to 5): ")
    dexterity = ask_number("Dexterity (-1 to 5): ")
    constitution = ask_number("Constitution (-1 to 5): ")
    intelligence = ask_number("Intelligence (-1 to 5): ")
    wisdom = ask_number("Wisdom (-1 to 5): ")
    charisma = ask_number("Charisma (-1 to 5): ")
    armor_class = ask_number("Armor class: ")
    max_hp = ask_number("Max HP: ")
    show_players(db_path)
    player_id = ask_number("Player id: ")
    add_character(db_path, name, ancestry, heritage, background, character_class, level, strength, dexterity, constitution, intelligence, wisdom, charisma, armor_class, max_hp, player_id)
    print("Character added.")


def ask_number(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a whole number.")
   
# zorgen dat als er bij edit niets wordt ingevuld in een bepaald veld dat die niet overschreden wordt naar "" ipv de oude waarde
def ask_text_or_keep(label, current):
    answer = input(f"{label} [{current}]: ")
    if answer == "":
        return current
    return answer


def ask_number_or_keep(label, current):
    while True:
        answer = input(f"{label} [{current}]: ")
        if answer == "":
            return current
        try:
            return int(answer)
        except ValueError:
            print("Please enter a whole number.")


def edit_character(db_path):
    show_characters(db_path)
    character_id = ask_number("Character id: ")
    character = get_character_by_id(db_path, character_id)
    if character is None:
        print("Character not found.")
    else:
        print("Press Enter to keep the current value.")
        character.name = ask_text_or_keep("Name", character.name)
        character.ancestry = ask_text_or_keep("Ancestry", character.ancestry)
        character.heritage = ask_text_or_keep("Heritage", character.heritage)
        character.background = ask_text_or_keep("Background", character.background)
        character.character_class = ask_text_or_keep("Class", character.character_class)
        character.level = ask_number_or_keep("Level", character.level)
        character.strength = ask_number_or_keep("Strength", character.strength)
        character.dexterity = ask_number_or_keep("Dexterity", character.dexterity)
        character.constitution = ask_number_or_keep("Constitution", character.constitution)
        character.intelligence = ask_number_or_keep("Intelligence", character.intelligence)
        character.wisdom = ask_number_or_keep("Wisdom", character.wisdom)
        character.charisma = ask_number_or_keep("Charisma", character.charisma)
        character.armor_class = ask_number_or_keep("Armor class", character.armor_class)
        character.max_hp = ask_number_or_keep("Max HP", character.max_hp)
        show_players(db_path)
        character.player_id = ask_number_or_keep("Player id", character.player_id)
        update_character(db_path, character)
        print("Character updated.")

def show_menu(db_path):
    choice = ""
    while choice != "0":
        print()
        print("=== Pathfinder Character Library ===")
        print("1. Show players")
        print("2. Add player")
        print("3. Show characters")
        print("4. Show character details")
        print("5. Add character")
        print("6. Edit character")
        print("7. Export characters to CSV")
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
                show_character_details(db_path)
            elif choice == "5":
                create_character(db_path)
            elif choice == "6":
                edit_character(db_path)
            elif choice == "7":
                export_characters(db_path, get_all_characters(db_path), "characters.csv")
                print("Characters exported to characters.csv.")
            elif choice == "0":
                print("Goodbye!")
            else:
                print("Invalid option.")
                
                
                
#Errors
        except PermissionError:
            print("Not exported: close characters.csv first.")
        except ValueError:
            print("Invalid input: please enter a whole number.")
        except sqlite3.Error as error:
            print(f"Not saved: {error}")