import sqlite3
from pathfinder_library.models.character import Character

def add_character(db_path, name, ancestry, heritage, background, character_class, level, strength, dexterity, constitution, intelligence, wisdom, charisma, armor_class, max_hp, player_id):
    connection = sqlite3.connect(db_path)
    try:
        connection.execute("INSERT INTO character(name, ancestry, heritage, background, character_class, level, strength, dexterity, constitution, intelligence, wisdom, charisma, armor_class, max_hp, player_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)", (name, ancestry, heritage, background, character_class, level, strength, dexterity, constitution, intelligence, wisdom, charisma, armor_class, max_hp, player_id))
        connection.commit()
    finally:
        connection.close()
   
def get_all_characters(db_path):
    connection = sqlite3.connect(db_path)
    rows = connection.execute("SELECT id, name, ancestry, heritage, background, character_class, level, strength, dexterity, constitution, intelligence, wisdom, charisma, armor_class, max_hp, player_id FROM character").fetchall()
    connection.close()

    characters = []
    for row in rows:
        characters.append(Character(row[0], row[1], row[2], row[3], row[4], row[5], row[6], row[7], row[8], row[9], row[10], row[11], row[12], row[13], row[14], row[15]))
    return characters
   

   
   
def get_character_by_id(db_path, character_id):
    connection = sqlite3.connect(db_path)
    row = connection.execute("SELECT id, name, ancestry, heritage, background, character_class, level, strength, dexterity, constitution, intelligence, wisdom, charisma, armor_class, max_hp, player_id FROM character WHERE id = ?", (character_id,)).fetchone()
    connection.close()

    if row is None:
        return None
    return Character(row[0], row[1], row[2], row[3], row[4], row[5], row[6], row[7], row[8], row[9], row[10], row[11], row[12], row[13], row[14], row[15])


def update_character(db_path, character):
    connection = sqlite3.connect(db_path)
    try:
        connection.execute(
            "UPDATE character SET name = ?, ancestry = ?, heritage = ?, background = ?, character_class = ?, level = ?, strength = ?, dexterity = ?, constitution = ?, intelligence = ?, wisdom = ?, charisma = ?, armor_class = ?, max_hp = ?, player_id = ? WHERE id = ?",
            (
                character.name,
                character.ancestry,
                character.heritage,
                character.background,
                character.character_class,
                character.level,
                character.strength,
                character.dexterity,
                character.constitution,
                character.intelligence,
                character.wisdom,
                character.charisma,
                character.armor_class,
                character.max_hp,
                character.player_id,
                character.character_id,
            ),
        )
        connection.commit()
    finally:
        connection.close()