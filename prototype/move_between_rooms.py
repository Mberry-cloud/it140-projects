"""Module Six Milestone starter for the simplified movement prototype Mariah Berry."""

# A dictionary for the simplified dragon text game.
# The dictionary links a room to other rooms.
rooms = {
    "Great Hall": {"south": "Bedroom"},
    "Bedroom": {"north": "Great Hall", "east": "Cellar"},
    "Cellar": {"west": "Bedroom"},
}


current_room = "Great Hall"
valid_directions = ["north", "south", "east", "west"]

while current_room != "exit":
    print(f"\nYou are in the {current_room}.")
    command = input('Enter your move (e.g. "go south") or "exit" to quit: ').strip().lower()
    if command == "exit":
        current_room = "exit"
        print("Thanks for playing! Come again!")
    elif command.startswith("go "):
        command_parts = command.split()
        if len(command_parts) == 2 and command_parts[1] in valid_directions:
            direction = command_parts[1]
            if direction in rooms[current_room]:
                current_room = rooms[current_room][direction]
            else:
                print("Not that way!")
        else:
            print("Invalid direction. Please enter north, south, east, or west.")
    else:
        print("Invalid command. Please enter "go [direction]" or "exit".")
        

