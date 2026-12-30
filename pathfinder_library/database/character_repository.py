import sqlite3

def add_character(db_path, name, ancestry, heritage, background, character_class, level, strength, dexterity, constitution, intelligence, wisdom, charisma, armor_class, max_hp, player_id):
   connection = sqlite3.connect(db_path)
   connection.execute("INSERT INTO character(name, ancestry, heritage, background, character_class, level, strength, dexterity, constitution, intelligence, wisdom, charisma, armor_class, max_hp, player_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)", (name, ancestry, heritage, background, character_class, level, strength, dexterity, constitution, intelligence, wisdom, charisma, armor_class, max_hp, player_id))
   connection.commit()
   connection.close()
   

   
   
