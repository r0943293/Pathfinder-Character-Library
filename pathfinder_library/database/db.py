




    
import sqlite3


def create_tables(db_path):
    connection = sqlite3.connect(db_path)
    connection.execute("PRAGMA foreign_keys = ON")

    connection.execute("""
                       
                       CREATE TABLE "player" (
                       	"id"	INTEGER,
                       	"name"	INTEGER NOT NULL,
                       	"discord"	INTEGER,
                       	PRIMARY KEY("Id")
                       )
                       """)

    connection.execute("""
            CREATE TABLE "character" (
        	"id"	INTEGER,
        	"name"	TEXT NOT NULL,
        	"ancestry"	TEXT NOT NULL,
        	"heritage"	TEXT NOT NULL,
        	"background"	TEXT NOT NULL,
        	"class"	TEXT NOT NULL,
        	"level"	INTEGER NOT NULL DEFAULT 1 CHECK("level" BETWEEN 1 AND 20),
        	"strength"	INTEGER NOT NULL CHECK("strength" BETWEEN -1 AND 5),
        	"dexterity"	INTEGER NOT NULL CHECK("dexterity" BETWEEN -1 AND 5),
        	"constitution"	INTEGER NOT NULL CHECK("constitution" BETWEEN -1 AND 5),
        	"intelligence"	INTEGER NOT NULL CHECK("intelligence" BETWEEN -1 AND 5),
        	"wisdom"	INTEGER NOT NULL CHECK("wisdom" BETWEEN -1 AND 5),
        	"charisma"	INTEGER NOT NULL CHECK("charisma" BETWEEN -1 AND 5),
        	"ac"	INTEGER NOT NULL CHECK("ac" > 0),
        	"hp"	INTEGER NOT NULL CHECK("hp" > 0),
        	"player_id"	INTEGER NOT NULL,
        	PRIMARY KEY("id"),
        	FOREIGN KEY("player_id") REFERENCES "player"("id")
        )
        
    """)

    connection.commit()
    connection.close()
        
        
        

       

        

        }

---

