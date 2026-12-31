# Pathfinder Character Library

## Inleiding
Een command-line-applicatie die spelerspersonages bijhoudt voor het TTRPG Pathfinder 2e.

## Taal
> **Let op:** de code en de interface van dit project zijn voornamelijk in het Engels geschreven. Ik gebruik deze app in een meertalige groep waarin Engels de voertaal is.

## Wat is Pathfinder?
Pathfinder Second Edition (PF2e) is een tabletop-rollenspel (TTRPG) van uitgeverij Paizo, verschenen in 2019 en in 2023 vernieuwd met de "Remaster" (onder meer Player Core). Net als bij Dungeons & Dragons maakt elke speler een personage, en een Game Master vertelt het verhaal en speelt de wereld. Met dobbelstenen beslis je of acties slagen.

### Personages (Characters)
Een personage bestaat uit:

- **ID:** een uniek ID 
- **Naam:** elk personage heeft een naam nodig.
- **Ancestry:** het volk, zoals human, elf, dwarf of goblin.
- **Heritage:** een variant binnen die ancestry.
- **Background:** wat het personage deed voor het een avonturier werd.
- **Class:** de rol in de groep, zoals fighter, wizard of cleric.
- **Level:** van 1 tot 20.
- **Attributes:** zes modifiers, 
    - Strength, 
    - Dexterity, 
    - Constitution, 
    - Intelligence, 
    - Wisdom,  
    - Charisma. 
    - Elk met een score van -1 tot 5.
- **Armor Class:** ook wel AC genoemd. Bepaald hoe sterk uw armor is. Dus hoe hoger deze value hoe moeilijker je kan gehit worden.
- **Max Health Points:** ook wel HP genoemd bepaald hoeveel leventjes je Character maximaal heeft.
- **Speler:** de speler die dit personage speelt (*en dus ook mag aanpassen feature nog in debate*)

### Spelers

- **ID:** een uniek ID
- **Naam:** naam van de speler
- **Discord** username van hun discord aangezien dit ons hoofdcommunicatie middel is.


## Functionaliteiten
- Character Creation
    - Aanmaken Characters
    - Opslaan Characters
    - Aanpassen Characters

- Overzicht zien van alle Characters
    - Alle details van één Character bekijken

- Spelers
    - Aanmaken van spelers
    - Overzicht zien van alle spelers

- Exporteren
    - Alle Characters exporteren naar CSV (`characters.csv`)

## Installatie
```
git clone https://github.com/r0943293/Pathfinder-Character-Library.git
cd Pathfinder-Character-Library
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy settings.example.py settings.py
```
Vul daarna het pad naar de database in `settings.py` in (zie Instellingenbestand) en start de app:
```
python main.py
```

### Database
De app gebruikt een SQLite-database. Als het bestand nog niet bestaat, maakt de app het zelf aan met lege tabellen. Met `python testdata.py` vul je een lege database met voorbeelddata.

Er zijn twee tabellen:

- **player:** id, name, discord (uniek)
- **character:** id, name, ancestry, heritage, background, character_class, level, strength, dexterity, constitution, intelligence, wisdom, charisma, armor_class, max_hp, player_id (verwijst naar player)

### Instellingenbestand
De locatie van de database staat in `settings.py`. Dit bestand zit niet in Git, `settings.example.py` is het voorbeeld:
```python
db_path = "C:/path/to/Pathfinder-Character-Library/pathfinder.db"
```
Vervang dit door het volledige pad op jouw computer, met `/` in plaats van `\`. De map moet al bestaan.