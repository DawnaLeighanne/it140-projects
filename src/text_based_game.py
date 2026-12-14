# Dawna Wirey

def show_instructions():
    print("Forgotten Carnival Adventure Game")
    print("Collect all 6 carnival items before entering the Ringmaster Tent.")
    print("Move commands: go North, go South, go East, go West")
    print("Add to Inventory: get item")
    print()


def show_status(current_room, inventory, rooms):
    print("---------------------------")
    print("You are in the", current_room)
    print("Inventory:", inventory)

    if "item" in rooms[current_room]:
        print("You see a", rooms[current_room]["item"])

    print("---------------------------")


def main():

    rooms = {
        'Carnival Entrance': {'North': 'Funhouse', 'East': 'Mirror Maze'},

        'Funhouse': {
            'South': 'Carnival Entrance',
            'East': 'Fortune Teller Tent',
            'item': 'Clown Nose'
        },

        'Mirror Maze': {
            'West': 'Carnival Entrance',
            'North': 'Abandoned Arcade',
            'item': 'Magic Mirror Shard'
        },

        'Fortune Teller Tent': {
            'West': 'Funhouse',
            'item': 'Crystal Ball'
        },

        'Abandoned Arcade': {
            'South': 'Mirror Maze',
            'East': 'Broken Carousel',
            'item': 'Prize Ticket'
        },

        'Broken Carousel': {
            'West': 'Abandoned Arcade',
            'North': 'Ferris Wheel',
            'item': 'Carousel Horse'
        },

        'Ferris Wheel': {
            'South': 'Broken Carousel',
            'East': 'Ringmaster Tent',
            'item': 'Golden Key'
        },

        'Ringmaster Tent': {
            'West': 'Ferris Wheel',
            'item': 'Zombie Ringmaster'
        }
    }

    current_room = 'Carnival Entrance'
    inventory = []

    show_instructions()

    while True:

        show_status(current_room, inventory, rooms)

        if current_room == 'Ringmaster Tent':
            if len(inventory) == 6:
                print("Congratulations! You collected all items and escaped the Forgotten Carnival!")
            else:
                print("GAME OVER! The Zombie Ringmaster caught you!")
            break

        command = input("Enter your move: ")

        if command.startswith("go "):

            direction = command[3:]

            if direction in rooms[current_room]:
                current_room = rooms[current_room][direction]
            else:
                print("You can't go that way.")

        elif command == "get item":
elif command == "get item":

    if "item" in rooms[current_room]:
        item = rooms[current_room]["item"]

        if item != "Zombie Ringmaster" and item not in inventory:
            inventory.append(item)
            del rooms[current_room]["item"]
            print(item, "collected!")

    else:
        print("There is no item in this room.")

        elif command == "exit":
            print("Thanks for playing!")
            break

        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()
