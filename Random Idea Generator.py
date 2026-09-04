import random
program = True
def intro():
    print("Random Ideas Generator")
    print("---------------------------")
    ideas={1:"Problems in school", 
        2: "Nature", 
        3: "Dreams", 
        4: "Insprired by content creator",
        5: "Time", 
        6: "Science",
        7: "Things to change about yourself",
        8: "Problems in the world",
        9: "Twist on an already existing product",
        10: "Something that is bothering you or your family"}
    print("Here is the Topic:")
    print(random.choice(list(ideas.values())))


def repeat():
    print(" ")
    print("Do you want to generate again?")
    print('Answer yes or no:')
    answer = input().lower()
    if answer == "yes":
        print("")
        intro()
        repeat()
    if answer == "no":
        exit()

intro()
repeat()