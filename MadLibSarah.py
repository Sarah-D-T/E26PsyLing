#This prints the welcome message and instruction
print() #prints an empty line to make space 
print("Welcome to my Madlib generator")
print()  
print("Please write your choice of words as inputs below, then press enter. You will then get a story.") 
print()

#Here it asks for input for the story
#while True repeats all that's indended beneath it, so the game can run again

while True:
    adjective1 = input("Enter an adjective starting with a consonant: ")  #inputs for the story
    name = input ("enter a person's name: ")
    verb = input("Enter a verb in -ing form: ")
    noun = input("Enter a noun (thing): ")
    number = input("Enter a number: ")
    animal = input("Enter an animal: ")
    pets_name = input("Enter a pet's name: ")
    emotion = input ("Enter a non-positive emotion: ")
    container = input ("Enter a type of container:  ")
    adjective2 = input ("Enter a negative adjective: ")
    adjective3 = input("Enter a positive adjective: ")

#story template
#f-string: makes it possible to fill in different input in curly brackets and makes it easy to read
# the triple quotes """ are used for multiline f-strings
    
    story = f""" 
    Last week I met a {adjective1} person whose name was {name}. {name} was {verb} in the street.
    I asked if {name} would hold my {noun} for {number} minutes because I had to go and search for my {animal} {pets_name}. 
    I was feeling {emotion} because my {animal} had run away. I soon found {pets_name} inside a {container}. 
    The {animal} looked {adjective2} but he was okay. 
    I went back to {name} and said "thank you, you are very {adjective3}". 
    I got my {noun} back and then I went home with my {animal}.
    """
#print the story with the chosen input words
#"\n" is another way to make an empty line, so that there is a space between the input and the story. The slash indicates that "n" is not  just text.
    
    print()
    print("Here is your story:") 
    print("\n" + story + "\n")
    
#This asks if the player wants to play again and plays again if "yes" is answered.
#.lower() lowercases the answer, so that "Yes" and "YES" are also counted as "yes"
#.strip() removes stray spaces
#if "yes" is not the answer the "thank you" message will show. Again I've added empty lines for readability.

    again = input("Do you want to play again? (yes/no): ").strip().lower()
    if again != "yes":
        break
        
print("\n" + "Thank you for trying my Madlib generator!" + "\n")