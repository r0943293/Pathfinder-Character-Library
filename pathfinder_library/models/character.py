class Character:
    def __init__(self, character_id, name, ancestry, heritage, background, character_class, level, strength, dexterity, constitution, intelligence, wisdom, charisma, armor_class, max_hp, player_id):
        self.character_id = character_id
        self.name = name
        self.ancestry = ancestry
        self.heritage = heritage
        self.background = background
        self.character_class = character_class
        self.level = level
        self.armor_class = armor_class
        self.max_hp = max_hp
        self.player_id = player_id
        # Attributes
        self.strength = strength
        self.dexterity=dexterity
        self.constitution = constitution
        self.intelligence = intelligence
        self.wisdom = wisdom
        self.charisma = charisma
 
    def __str__(self):
        return f"{self.name}: level {self.level} {self.ancestry} {self.character_class}"