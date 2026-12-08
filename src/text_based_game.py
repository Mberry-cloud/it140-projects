"""Project Two starter for the student's text-based adventure game."""

# Author: Mariah Berry


def show_instructions():
    """Display the game objective and available commands."""
    print("The Velvet Nightshade: Toxic Noir")
    print("Collect all 6 items to break the pheromone trance and defeat Lilith Belladonna!")
    print("Move commands: go South, go North, go East, go West")
    print("Add to Inventory: get 'item name'\n")
    


def show_status(current_room, inventory, rooms):
    """Display the player's current game status."""
    print(f"Your are in the {current_room}")
    print(f"Inventory: {inventory}")
    if "item" in rooms[current_room]:
        print(f"You see a {rooms[current_room]['item']}")
    print("-" * 20)
    


def main():
    """Run the main gameplay loop."""
    rooms = {
        'Velvet Foyer': {
            'North': 'Emerald VIP Vault',
            'East': 'Sunken Bar'
        },
        'Sunken Bar': {
            'West': 'Velvet Foyer',
            'North': 'Bioluminescent Terrace',
            'item': 'Silver Flask'
        },
        'Bioluminescent Terrace': {
            'South': 'Sunken Bar',
            'North': 'Dressing Room',
            'item': 'UV Flashlight'
        },
        'Dressing Room': {
            'South': 'Bioluminescent Terrace',
            'East': 'Perfume Atelier',
            'item': 'Silk Scarf'
        },
        'Perfume Atelier': {
            'West': 'Dressing Room',
            'East': 'Champagne Cellar',
            'item': 'Neutralizing Elixir'
        },
        'Champagne Cellar': {
            'West': 'Perfume Atelier',
            'South': 'Security Booth',
            'item': 'Master Keycard'
        },
        'Security Booth': {
            'North': 'Champagne Cellar',
            'South': 'Emerald VIP Vault',
            'item': 'Encrypted Ledger'
        },
        'Emerald VIP Vault': {
            'South': 'Velvet Foyer',
            'North': 'Security Booth',
            'villain': 'Lilith Belladonna'
        }
    }
current_room = 'Velvet Foyer'
inventory = []
total_items = 6

show_instructions()

while True:
    show_status(current_room, inventory, rooms)
    if 'villain' in rooms[current_room]:
        villain_name = rooms[current_room]['villain']
        if len(inventory) == total_items:
            print(f"Congratulations! You have collected all items and defeated {villain_name}!")
        else:
            print(f"GAME OVER! You encountered {villain_name} without all 6 items in your inventory.")
        print("Thanks for playing! Come back soon!")
        break

    move = input("Enter your move:\n").strip()
    if move.lower().startswith("go "):
        direction = move[3:].strip().capitalize()
        if direction in rooms[current_room]:
            current_room = rooms[current_room][direction]
        else:
            print("Can't go that way!")
    elif move.lower(),startswith("get "):
        item_name = move[4:].strip()
        if "item" in rooms[current_room] and rooms[current_room]["item"].lower() == item_name.lower():
            collected_item = rooms[current_room]["item"]
            inventory.append(collected_item)
            print(f"{collected_item} retrieved!")
            del rooms[current_room]["item"]
        else:
            print(f"Can't get {item_name}!")
else:
    print("Invalid command! Use 'go [Direction]' or 'get [Item Name]'.")

if __name__ == "__main__":
    main()
