import sqlite3
def add_player(db_path, name, discord):
   connection = sqlite3.connect(db_path)
   connection.execute("INSERT INTO player(name,discord) VALUES(?,?)", (name, discord))
   connection.commit()
   connection.close()
   
   
