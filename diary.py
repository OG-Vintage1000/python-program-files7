import os
from os import strerror
from datetime import datetime

# Checking if diary.txt exists
print(os.listdir())


# providing timestamp to diary text file
now = datetime.now()
timestamp = now.strftime("%m/%d/%Y %H:%M:%S\n")


try:
    # diary.txt does not exist. Creating file and given prompt to enter a few words.
    #file = open('diary.txt', 'wt')
    
    text = input("Here's your chance to write a novel:\n")
    with open('diary.txt', 'a') as file:
        file.write(timestamp)
        file.write(f"{text}\n")               
    file.close()
except IOError as e:
    print("I/O error occurred: ", strerror(e.errno))

# printing out contents of diary.txt to console
try:
    file = open('diary.txt', 'rt')
    content = file.read()
    print(content)
    file.close()
except IOError as e:
    print("I/O error occurred: ", strerror(e.errno))

# can create a text file that collects the latest input and their timestamps