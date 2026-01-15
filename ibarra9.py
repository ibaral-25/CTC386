#Ibarra
#Lab 8A

def celcalc_function():
        y = int(input(print("Enter the current temperature in Fahrenheit.\n")))
        celsius = (y-32)*(5/9)
        print("The temperature in celsius is",celsius)

name = input(print("Hello, please enter your name."))

print("Menu Options for Today:\n")

print("Option 1.\n")

print("Option 2.\n")

print("Option 3.\n")

print ("Option 4.\n")

print ("Option 5.\n")

x = int(input(print("Pick an option 1-5.\n")))

while (x not in range(1,6)):
        x = int(input(print("Please enter 1, 2, 3, 4 or 5.\n")))

if(x == 1):
        print("Why should you never trust an atom?\n")
        print("because they make up everything!\n")

elif(x == 2):
        for i in range(15):
                print(name)
elif(x == 3):
        y = int(input(print("Enter a number.\n")))
        for i in range(y):
                print("Where there is love there is life.<3")
elif(x == 4):
        print("Welcome to the guessing game!\n")
        x = 0
        while (x!=25):
                x = float(input("Guess my number if you dare!It is between 0-100.\n"))
                if (x>=0) and (x<=25):
                        print("Your guess is too low, try again.")
                elif(x>=25) and (x<=100):
                        print("Your guess is to high, try again.")
                else:
                        print("Out of range, please enter a number between 0-100")
        print("You guess correctly! I would go buy a lottery ticket!")

elif(x == 5):
        celcalc_function()
