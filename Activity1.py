print("="*10)
print(" WELCOME TO YOUR RIDE BUILDER ")
print("="*10, "\n")
print("Enter 1 for Bike")
print("Enter 2 for Car")
choice = int(input())
print("")

if choice == 1:
    print("You have chosen a bike!\n")
    print('What kind of bike do you want?')
    print('Enter 1 for Scooty')
    print('Enter 2 for Mountain Bike')
    bike = int(input())
    if bike == 1:
        print("You have chosen a Scooty:-")
        print("Model: Honda Hero S200")
        print("Top Speed: 75kmph")
        print("Suitable for city rides\n")
    elif bike == 2:
        print("You have chosen a Mountain Bike")
        print("Model: Ducati 300S")
        print("Top speed: 105kmph")
        print("Suited for offroading\n")
    else:
        print("Invalid choice - Please enter 1 or 2 only.")
elif choice == 2:
    print("You have chosen a car!\n")
    print("Choose what type of car you want:")
    print("Enter 1 for an SUV")
    print("Enter 2 for a Sedan")
    print("Enter 3 for a Supercar")
    car = int(input())
    if car == 1:
        print("\nYou have chosen an SUV")
        print("Model: Toyota Highlander")
        print("Top speed: 150kmph")
        print("Suited for long rides/main road")
    elif car == 2:
        print("\nYou have chosen a Sedan")
        print("Model: BMW X12")
        print("Top Speed: 155kmph")
        print("Suited for everyday city rides")
    elif car == 3:
        print("You have chosen a Supercar")
        print("Model: Porche 911")
        print("Top Speed: 213kmph")
        print("Suited for luxury rides and show off looks and speed")
    else:
        print("Invalid choice - Enter 1, 2 or 3 only please!")
else:
    print("Invalid choice - enter 1 or 2 only please!")