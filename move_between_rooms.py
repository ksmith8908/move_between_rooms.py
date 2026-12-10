rooms = {
    'Great Hall': {'south': 'Bedroom', 'east': 'Cellar'},
    'Cellar': {'west': 'Bedroom', 'east': 'Study'},
    'Kitchen': {'west': 'Great Hall', 'north': 'Study'},
    'Study': {'west':'Library', 'south': 'kitchen'},
    'exit': {},
}

directions = {'north', 'south', 'east', 'west'}

# start the player in the Hall
current_room = 'Great Hall'

#print welcome message and move commands
print("Welcome to The Text Adventure Game")
print("Move commands: go south, go north, go east, go west")
print("To quit, enter exit.")

# loop forever

while current_room != "exit":
    print(f"\nYou are in the {current_room}.")
    command = input("Enter your command: ").lower().split()

    if command == ["exit"]:
        current_room = "exit"
    elif len(command) == 2 and command[0] == "go" and command[1] in directions:
        direction = command[1]
        next_room = rooms[current_room].get(direction)

        if next_room is None:
            print(f"You can't go {direction}.")
        else:
            current_room = next_room
    else:
            print("Invalid command. Enter 'go' followed by a direction, or 'exit'.")

print("Bye, thanks for playing!")
