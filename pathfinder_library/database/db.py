




    
import sqlite3


def create_tables(db_path):
    connection = sqlite3.connect(db_path)
    connection.execute("PRAGMA foreign_keys = ON")

    connection.execute("""
                       
                       CREATE TABLE IF NOT EXISTS "player" (
                       	"id"	INTEGER,
                       	"name"	TEXT NOT NULL,
                       	"discord"	TEXT UNIQUE,
                       	PRIMARY KEY("id")
                       )
                       """)

    connection.execute("""
            CREATE TABLE IF NOT EXISTS "character" (
        	"id"	INTEGER,
        	"name"	TEXT NOT NULL,
        	"ancestry"	TEXT NOT NULL,
        	"heritage"	TEXT NOT NULL,
        	"background"	TEXT NOT NULL,
        	"character_class"	TEXT NOT NULL,
        	"level"	INTEGER NOT NULL DEFAULT 1 CHECK("level" BETWEEN 1 AND 20),
        	"strength"	INTEGER NOT NULL CHECK("strength" BETWEEN -1 AND 5),
        	"dexterity"	INTEGER NOT NULL CHECK("dexterity" BETWEEN -1 AND 5),
        	"constitution"	INTEGER NOT NULL CHECK("constitution" BETWEEN -1 AND 5),
        	"intelligence"	INTEGER NOT NULL CHECK("intelligence" BETWEEN -1 AND 5),
        	"wisdom"	INTEGER NOT NULL CHECK("wisdom" BETWEEN -1 AND 5),
        	"charisma"	INTEGER NOT NULL CHECK("charisma" BETWEEN -1 AND 5),
        	"armor_class"	INTEGER NOT NULL CHECK("armor_class" > 0),
        	"max_hp"	INTEGER NOT NULL CHECK("max_hp" > 0),
        	"player_id"	INTEGER NOT NULL,
        	PRIMARY KEY("id"),
        	FOREIGN KEY("player_id") REFERENCES "player"("id")
        )
        
    """)

    connection.commit()
    connection.close()
        



