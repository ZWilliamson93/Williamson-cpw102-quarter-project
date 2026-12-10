import random
from adventurelib import Room, Item, Bag, say


Room.items = Bag()
Room.enemy = None





ROOM_DESCRIPTIONS = [
    "You are in a damp, echoing cavern.",
    "You stand in an overgrown courtyard with broken statues.",
    "You enter a dusty library filled with rotting books.",
    "You are in a narrow hallway lit by flickering torches.",
    "You step into a misty swamp with twisted trees.",
    "You see a broken door you proceed to go inside, it has a dim light and all you can smell is the stench of blood!!",
    "A Portal appears......You walk into it that leads you to hell",
    "A beam of light surrounds you and upducts you.......you are surrounded by clouds.."

]


ITEM_TEMPLATES = [
    ("rusty sword", "sword", 6),
    ("iron axe", "axe", 9),
    ("wooden club", "club", 3),
    ("healing potion", "potion", 0),
    ("blood dripping dagger", "dagger", 3),
    ("holy sword", "sword", 20),
    ("katana", "katana", 12)
    
]

ENEMY_TEMPLATES = [
    {"name": "goblin", "hp": 20, "damage": 5},
    {"name": "skeleton", "hp": 25, "damage": 7},
    {"name": "giant spider", "hp": 15, "damage": 4},
    {"name": "wild wolf", "hp": 12, "damage": 3},
    {"name": "boar", "hp": 12, "damage": 4},
    {"name": "demon boss", "hp": 60, "damage": 12}
]

OPPOSITES = {
    "north": "south",
    "south": "north",
    "east": "west",
    "west": "east"
}


player_hp = 50
inventory = Bag()

starting_room = Room("You are in a dark cave. A faint breeze blows from multiple directions. What direction would you wanna procceed heading in??")
starting_room.items = Bag()
current_room = starting_room



def populate_room(room):
    
    room.items = Bag()
    
    
    if random.random() < 0.5:
        name, alias, dmg = random.choice(ITEM_TEMPLATES)
        item = Item(name, alias)
        item.damage = dmg
        room.items.add(item)
        
    
    if random.random() < 0.45:
        template = random.choice(ENEMY_TEMPLATES)
        
        room.enemy = template.copy()


def create_connected_room(from_room, direction):
    
    new_room = Room(random.choice(ROOM_DESCRIPTIONS))
    populate_room(new_room)
    
    
    setattr(from_room, direction, new_room)
    setattr(new_room, OPPOSITES[direction], from_room)
    return new_room



def look():
    say(current_room)
    
    
    exits = [d for d in ('north', 'south', 'east', 'west') if getattr(current_room, d, None)]
    if exits:
        say("Known exits: " + ", ".join(exits))
        
    
    for item in current_room.items:
        say(f"A {item} is lying here.")
        
    
    if current_room.enemy:
        enemy = current_room.enemy
        say(f"A hostile {enemy['name']} is here! (HP: {enemy['hp']})")


def go(direction):
    global current_room
    if direction not in OPPOSITES:
        say("You can't go that way.")
        return

    if current_room.enemy:
        say(f"The {current_room.enemy['name']} blocks your path! You must attack or flee.")
        return

    next_room = getattr(current_room, direction, None)
    
    
    if next_room is None:
        next_room = create_connected_room(current_room, direction)
        
    current_room = next_room
    say(f"You go {direction}.")
    look()


def take(item_name):
    obj = current_room.items.take(item_name)
    if obj:
        say(f"You pick up the {obj}.")
        inventory.add(obj)
    else:
        say(f"There is no {item_name} here.")


def flee():
    global current_room, player_hp
    enemy = current_room.enemy
    if not enemy:
        say("There is nothing to flee from.")
        return

    
    exits = [d for d in ('north', 'south', 'east', 'west') if getattr(current_room, d, None)]
    
    
    if exits and random.random() < 0.5:
        escape_dir = random.choice(exits)
        current_room = getattr(current_room, escape_dir)
        say(f"You manage to slip past the {enemy['name']} and flee {escape_dir}!")
        look()
    else:
        player_hp -= enemy["damage"]
        say(f"You try to run, but the {enemy['name']} blocks your escape and strikes you for {enemy['damage']} damage! (Your HP: {player_hp})")

def drop(item_name):
    obj = inventory.take(item_name)
    if not obj:
        say(f"You do not have a {item_name}.")
    else:
        say(f"You drop the {obj}.")
        current_room.items.add(obj)


def show_inventory():
    say(f"Your HP: {player_hp}")
    say("You have:")
    if not inventory:
        say("Nothing.")
    for thing in inventory:
        say(f"- {thing}")


def get_best_weapon_damage():
    
    best = 3
    for item in inventory:
        dmg = getattr(item, "damage", 0)
        if dmg > best:
            best = dmg
    return best


def attack():
    global player_hp
    enemy = current_room.enemy
    if not enemy:
        say("There is nothing here to attack.")
        return

   
    dmg = get_best_weapon_damage()
    enemy["hp"] -= dmg
    say(f"You strike the {enemy['name']} for {dmg} damage!")

    
    if enemy["hp"] <= 0:
        say(f"You defeated the {enemy['name']}!")
        current_room.enemy = None
        return


    player_hp -= enemy["damage"]
    say(f"The {enemy['name']} hits you back for {enemy['damage']} damage! (Your HP: {player_hp})")


def use_potion():
    global player_hp
    potion = inventory.take("potion")
    if potion:
        player_hp = min(50, player_hp + 20)
        say(f"You drink the healing potion and recover HP! (Your HP: {player_hp})")
    else:
        say("You don't have a healing potion.")


if __name__ == "__main__":
    print("Welcome To Wonderland!!")
    print("The Adventure Game that Never Ends!!.........UNLESS YOU GIVE UP!!!! Just Type Exit and your Story Ends Here!!")
    print("Type look to see what room you are in and you can chose to go in either North,East,South or West Direction.")
    print("To pick up a item simply type take and items name then it will be put into inventory.")
    print("To Attack a Enemy simply just type attack and to leave a room simply type direction to go or flee to flee.")
    look()

    while True:
        if player_hp <= 0:
            say("You have fallen in battle. Game Over!")
            break

        command = input("\n> ").strip().lower()

        if command in ('north', 'south', 'east', 'west'):
            go(command)
        elif command.startswith('go '):
            go(command[3:].strip())
        elif command.startswith('take '):
            take(command[5:].strip())
        elif command.startswith('drop '):
            drop(command[5:].strip())
        elif command == 'attack':
            attack()
        elif command in ('heal', 'use potion', 'drink potion'):
            use_potion()
        elif command == 'look':
            look()
        elif command in ('inventory', 'i'):
            show_inventory()
        elif command == 'flee':
            flee()
        elif command in ('quit', 'exit'):
            say("Thanks for playing!")
            break
        else:
            say("Commands: north/south/east/west, take [item], drop [item], attack, heal, look, inventory, quit")