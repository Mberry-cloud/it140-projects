"""Module Six Milestone starter for the simplified movement prototype Mariah Berry."""

# A dictionary for the simplified dragon text game.
# The dictionary links a room to other rooms.
rooms = {
    "Great Hall": {"South": "Bedroom"},
    "Bedroom": {"North": "Great Hall", "East": "Cellar"},
    "Cellar": {"West": "Bedroom"},
}


current_room = "Great Hall"
valid_directions = ["North", "South", "East", "West"]

while current_room != "Exit":
    print(f"\nYou are in the {current_room}.")
    command = input('Enter your move (e.g. "go South") or "Exit" to quit: ').strip().title()
    if command == "Exit":
        current_room = "Exit"
        print("Thanks for playing! Come again!")
    elif command.startswith("Go "):
        command_parts = command.split()
        if len(command_parts) == 2 and command_parts[1] in valid_directions:
            direction = command_parts[1]
            if direction in rooms[current_room]:
                current_room = rooms[current_room][direction]
            else:
                print("Not that way!")
        else:
            print("Invalid direction. Please enter North, South, East, or West.")
    else:
        print('Invalid command. Please enter "go [direction]" or "Exit".')
        

        print('Invalid command. Please enter "go [direction]" or "Exit".')
        

