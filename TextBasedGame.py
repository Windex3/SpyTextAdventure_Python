#Justin Layne Vaughn

def show_instructions():
    print('Welcome to the spy text based game!')
    print('Inorder to win you must collect all 6 items')
    print()
    print("You are a spy sent to find some dirt on one of your bosses political enemy's. After finding the dirt, you're caught and must escape. If you fail, not only will you die, but your boss will lose the election.")
    print("As you are fleeing you see who's after you. Its Black Viper, another top of the line spy. Fleeing through the woods towards a safe house you cut yourself on a branch.")
    print('Finally, after what feels like forever, you make it to the safe house, but theres a problem. The power is out, and you dont know the layout.')
    print("After about 5 minutes in the house you hear what sounds like a window breaking from the other side of the house..... you're not alone.")
    print()
    print('Move commands: go North, go South, go East, go West, get item name(first letter(s) is capital)')

def get_command(current_room, inventory, rooms):
    print('-----------------')
    print('You are in the', current_room)
    #checks to see if there's an item in the current room, if there is then it tells the player what item is in the room
    if 'Item' in rooms[current_room]:
        print('You see a', rooms[current_room]['Item'])
    print('Inventory:', inventory)
    print('Enter your move:')

    #Gets the input and puts the first word into first_word, and the second word into choice
    liist = input().split()
    first_word = liist[0]
    choice = ' '.join(liist[1:])
    #Returns a tuple of both of the words to be used later
    return first_word, choice

def main():
    #Creates a blank list for inventory, and creates a dictionary that links all rooms with the available directions and items if available
    inventory = []
    rooms = {
        'Living Room' : {'North' : 'Bedroom', 'West' : 'Bathroom', 'South' : 'Walk-in Closet', 'East' : 'Hallway'},#Starting room
        'Bathroom' : {'East' : 'Living Room', 'Item' : 'First Aid Kit'},
        'Walk-in Closet' : {'North' : 'Living Room', 'East' : 'Armory', 'Item' : 'Night Vision Goggles'},
        'Bedroom' : {'South' : 'Living Room', 'East' : 'Garage', 'Item' : 'Bulletproof Vest'},
        'Garage' : {'West' : 'Bedroom', 'Item' : 'Helmet'},
        'Kitchen' : {'South' : 'Hallway'}, #Has the villain
        'Hallway' : {'North' : 'Kitchen', 'West' : 'Living Room', 'South' : 'Armory', 'Item' : 'Keycard'},
        'Armory' : {'North' : 'Hallway', 'West' : 'Walk-in Closet', 'Item' : 'Pistol'}
    }
    #Sets current room to the starting room
    current_room = 'Living Room'
    #call to the function that shows the instructions to the game
    show_instructions()

    #Starts the main while loop for the game
    while True:
        #Unpacks the tuple that is returned from the get_command function
        first_word, choice = get_command(current_room, inventory, rooms)
        #This if else branches decide what to do based on the first word entered by the player
        if first_word == 'go':
            #Checks to see if the user entered choice is in the dictionary, and if so sets a temp variable to the room
            if choice in rooms.get(current_room):
                temp = rooms[current_room][choice]
                #This if else statement checks if the player has the Keycard before entering the Armory
                if temp == 'Armory':
                    if 'Keycard' in inventory:
                        current_room = 'Armory'
                    else:
                        print("You can't enter the Armory without the Keycard")
                else:
                    current_room = rooms[current_room][choice]
            #If the program makes it this far then the entered command is not available for the current room
            elif choice in ['North', 'South', 'East', 'West']:
                print("You can't go that way!")
            else:
                print('Invalid Command!')
        elif first_word == 'get':
            #Adds the item in the room to the inventory, and then deletes that item from the dictionary
            if 'Item' in rooms[current_room] and choice == rooms[current_room]['Item']:
                inventory.append(choice)
                del rooms[current_room]['Item']
            #If the program makes it this far then the entered item is not in this room
            elif choice in ['Bulletproof Vest', 'Helmet', 'First Aid Kit', 'Keycard', 'Pistol', 'Night Vision Goggles']:
                print('Item is not in this room!')
            else:
                print('Invalid Item!')
        else:
            print('Invalid Command!')
            #Checks how many items are in the inventory and decides the players fate depending on the number
        if current_room == 'Kitchen':
            print('You are in the Kitchen')
            print('You see a figure hiding in the shadows...Its Black Viper')
            if len(inventory) == 6:
                print('You got the jump on Black Viper and easily kill him.')
                break
            elif 5 >= len(inventory) >= 3:
                print('Black Viper barley kills you.')
                break
            else:
                print('You were so under prepared that Black Viper demolished you.')
                break





if __name__ == '__main__':
        main()