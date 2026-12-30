from db import add_spot, get_spots

def askingQs():

    while True:
        spot = input("Please enter the spot you want to add: ")
        if len(spot.strip()) == 0:
            print("That is an invalid input")
        else:
            break

            
    while True:
        try:
            rating = int(input("Enter a rating from 1-5: "))
            if rating <1 or rating > 5:
                print("Your rating must be from 1-5")
            else:
                break
        except ValueError:
            print("Your rating must be a number")
    comment = input("Please enter your comments: ")


    add_spot(spot, rating, comment)
    

    
    




def add_menu():
    while True:

        print("1: Add a spot")
        print("2: Show all spots")
        print("3: Quit")
        try:
            num = int(input("Pick a number from the menu: "))
            if num == 1:
                askingQs()
            elif num == 2:
                spots = get_spots()

                if len(spots) == 0:
                    print("No spots listed yet")
                else:
                    for dict in spots:
                        print(f"spot: {dict['spot']}, rating: {dict['rating']}, comments: {dict['comment']}")

            elif num == 3:
                break
            else:
                print("Pick a number from 1-3")
        except ValueError:
            print("Pick a number from 1-3")
    

add_menu()