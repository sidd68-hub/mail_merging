#TODO: Create a letter using starting_letter.txt 
#for each name in invited_names.txt
#Replace the [name] placeholder with the actual name.
#Save the letters in the folder "ReadyToSend".
    
#Hint1: This method will help you: https://www.w3schools.com/python/ref_file_readlines.asp
    #Hint2: This method will also help you: https://www.w3schools.com/python/ref_string_replace.asp
        #Hint3: THis method will help you: https://www.w3schools.com/python/ref_string_strip.asp

file_path = "./Input/Names/invited_names.txt"
PLACEHOLDER = "[name]"

with open(file_path, "r") as file:
    names = file.readlines()
    print(names)

with open("./Input/Letters/starting_letters.docx") as starting_letters:
    letter_content = starting_letters.read()
    for name in names:
        stripped_name = name.strip()
        new_letter = letter_content.replace(PLACEHOLDER, stripped_name)
        with open(f"./Output/ReadyToSend/letter_for_{stripped_name}.docx", mode="w") as output_file:
            output_file.write(new_letter)

        print(new_letter)



