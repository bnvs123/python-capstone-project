
def aboutyou():
    age = int(input("How old are you: "))
    print(f"That's cool!, I'm also {age} years old?. ")
    height = (input("How tall are you?: "))
    print(f"Wow!!, I wish I was {height}.")
    color = input("What is your favorite color?: ")
    print(f"I really like the color {color} too.")
    sport = input("Do you play any sports[yes/no]: ").lower()
    if sport == "yes":
       sport = input(("What sport do you play: "))
       print(f"I play {sport} too!!")
    if sport == "no":
        print("Aww man, You should play some sports.")
    game = (input("What games do you play: "))
    print (f"Wow!!, what a coincidence,{game} is my favorite game!")
    print("Well it was nice talking to you, Goodbye. ")


def longestword():
    word = input("Would you like to know what the longest word that is defined in a dictionary.[yes/no]: ").lower()
    if word == "yes":
        print("Well the longest word in the world that defined is \nPneumonoultramicroscopicsilicovolcanoconiosis")

    if word == "no":
        print("Why'd you pick this option then? See ya.")


def funfacts():
    print("Here are some fun facts(press enter to go to the next fact): ")

    fun_facts = [
        "Did you know that Honey never spoils.",
        "Did you know that Bananas are berries, but strawberries aren't.",
        "Octopuses have three hearts.",
        "Did you know a day on Venus is longer than a year on Venus.",
        "Did you know Sharks existed before trees.",
         "There are more stars in the universe than grains of sand on Earth.",
        "Sloths can hold their breath longer than dolphins.",
        "Wombat poop is cube-shaped.",
        "Did you know that Sea otters hold hands while sleeping.",
        " And finally did you know Cows have best friends and get stressed when separated."
]

    print("Press Enter to see each fun fact:")

    for fact in fun_facts:
        input()     
        print(fact)










def calculator():
    print("Choose operation:")
    print("1.Add  2.Subtract  3.Multiply  4.Divide")

    choice = int(input("Enter choice (1-4): "))
    x = int(input("First number: "))
    y = int(input("Second number: "))

    if choice == 1:
        z = x + y
        print(f"The addition of {x} and {y} is {z}")

    elif choice == 2:
        z = x - y
        print(f"The subtraction of {x} and {y} is {z}")

    elif choice == 3:
        z = x * y
        print(f"The multiplication of {x} and {y} is {z}")

    elif choice == 4:
        if y!=0:
            z = x / y
            print(f"The division of {x} and {y} is {z}")
        else:
            print("You cannot divide a number by 0")

    else:
        print("Invalid choice")



def testforclasses():
    print("Choose a subject to test yourself:")
    print("1. Math  2. Science  3. English  4. History")
    subject = int(input("Enter subject number: "))
    score = 0

    if subject == 1:
        # Math
        ans = int(input("7 + 5 = "))
        if ans == 12:
            print("Correct!")
            score += 1
        else:
            print("Wrong!")
        
        ans = int(input("9 - 4 = "))
        if ans == 5:
            print("Correct!")
            score += 1
        else:
            print("Wrong!")

        ans = int(input("6 * 3 = "))
        if ans == 18:
            print("Correct!")
            score += 1
        else:
            print("Wrong!")

        ans = int(input("20 / 4 = "))
        if ans == 5:
            print("Correct!")
            score += 1
        else:
            print("Wrong!")

        ans = int(input("2^3 = "))
        if ans == 8:
            print("Correct!")
            score += 1
        else:
            print("Wrong!")

    elif subject == 2:
        # Science
        ans = input("Planet we live on: ").lower()
        if ans == "earth":
            print("Correct!")
            score += 1
        else:
            print("Wrong!")

        ans = input("H2O is: ").lower()
        if ans == "water":
            print("Correct!")
            score += 1
        else:
            print("Wrong!")

        ans = input("Force pulling objects down: ").lower()
        if ans == "gravity":
            print("Correct!")
            score += 1
        else:
            print("Wrong!")

        ans = input("Sun is a: ").lower()
        if ans == "star":
            print("Correct!")
            score += 1
        else:
            print("Wrong!")

        ans = input("Humans breathe: ").lower()
        if ans == "oxygen":
            print("Correct!")
            score += 1
        else:
            print("Wrong!")

    elif subject == 3:
        # English
        ans = input("I ___ happy: ").lower()
        if ans == "am":
            print("Correct!")
            score += 1
        else:
            print("Wrong!")

        ans = input("Plural of 'mouse': ").lower()
        if ans == "mice":
            print("Correct!")
            score += 1
        else:
            print("Wrong!")

        ans = input("Opposite of 'hot': ").lower()
        if ans == "cold":
            print("Correct!")
            score += 1
        else:
            print("Wrong!")

        ans = input("She ___ a book: ").lower()
        if ans == "reads":
            print("Correct!")
            score += 1
        else:
            print("Wrong!")

        ans = input("Synonym of 'big': ").lower()
        if ans == "large":
            print("Correct!")
            score += 1
        else:
            print("Wrong!")

    elif subject == 4:
        # History
        ans = input("First President of USA: ").lower()
        if ans == "george washington":
            print("Correct!")
            score += 1
        else:
            print("Wrong!")

        ans = input("Year Columbus discovered America: ").lower()
        if ans == "1492":
            print("Correct!")
            score += 1
        else:
            print("Wrong!")

        ans = input("World War II ended in: ").lower()
        if ans == "1945":
            print("Correct!")
            score += 1
        else:
            print("Wrong!")

        ans = input("Pyramids are in which country? ").lower()
        if ans == "egypt":
            print("Correct!")
            score += 1
        else:
            print("Wrong!")

        ans = input("Who wrote 'Romeo and Juliet'? ").lower()
        if ans == "shakespeare":
            print("Correct!")
            score += 1
        else:
            print("Wrong!")

    print(f"Your score: {score} out of 5")











name = input("Hi!! my name is Alexa, What do you want me to call you? ")
print(f"Hello {name}")

print()
print("What would you like to do today? ")
print("1.About You")
print("2.Longest Word")
print("3.Fun Facts")
print("4.Calculator")
print("5.School Test for All Classes")
print("6.Exit")

option = int(input("Enter a number[1-6]: "))


if option == 1:
    aboutyou()

elif option == 2:
    longestword()

elif option == 3:
    funfacts()

elif option == 4:
    calculator()

elif option == 5:
    testforclasses()

elif option == 6:
    print("Good Bye")

else:
    print("INVALID NUMBER")
