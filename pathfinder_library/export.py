import csv
from pathfinder_library.database.player_repository import get_player_name

def export_characters(db_path, characters, file_name):
    velden = ["id", "name", "ancestry", "heritage", "background", "class", "level", "strength", "dexterity", "constitution", "intelligence", "wisdom", "charisma", "armor_class", "max_hp", "player_id", "player_name"]
    with open(file_name, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=velden ,delimiter=";")
        writer.writeheader()
        for character in characters:
            writer.writerow({
                "id": character.character_id,
                "name": character.name,
                "ancestry": character.ancestry,
                "heritage": character.heritage,
                "background": character.background,
                "class": character.character_class,
                "level": character.level,
                "strength": character.strength,
                "dexterity": character.dexterity,
                "constitution": character.constitution,
                "intelligence": character.intelligence,
                "wisdom": character.wisdom,
                "charisma": character.charisma,
                "armor_class": character.armor_class,
                "max_hp": character.max_hp,
                "player_id": character.player_id,
                "player_name": get_player_name(db_path, character.player_id),
            })
            