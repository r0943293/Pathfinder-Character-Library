class Player:
    def __init__(self, player_id, name, discord):
        self.player_id = player_id
        self.name = name
        self.discord = discord
        
    def __str__(self):
        return f"{self.name} / id {self.player_id} / discord: {self.discord}"

          
          
          
          
          

