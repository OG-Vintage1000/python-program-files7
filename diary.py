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
    file = open('diary.txt', 'wt')    
    text = input("Here's your chance to write a novel: ")
    file.write(timestamp)
    file.write(text)
    file.close()
except IOError as e:
    print("I/O error occurred: ", strerror(e.errno))

# printing out contents of diary.txt to console
try:
    file = open('diary.txt', 'rt')
    content = file.read()
    print(content)
except IOError as e:
    print("I/O error occurred: ", strerror(e.errno))

# challenge is to add to txt file and provide an output of all entries