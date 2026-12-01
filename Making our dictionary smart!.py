#Quick Recap- We have made the v1 of our dictionary 
#Now let's add more features to it
#In this version, user can enter any data and we can print the meaning
#If the word is not found, we display a message that says "Word not found"


#uncomment the line below


#import json

#Do you remember what this line does?

#uncomment the line below

#data=json.load(open("data.json"))

#Task 1- Getting the Input!

#Now that we have loaded the JSON file, let's ask the user for a word

#uncomment the line below 

#word = input("Enter word: ")

#Here we are getting input from the user in the form of a word

#Task 2- Functioning it!

#Now let's create a function to take the word and print if the word is present in the dictionary or not

#uncomment the lines and find out!

#def find(w):
  #here our function takes w as as input, we will pass w later
   
   #Task 3- Check check check!
   #We need to check if the word is found in the data or not
  #if w in data:
    #return data[w]
    #If the data is found, we print the meaning
  #else:
    #Can you return a message that asks the user to check the spelling


    #If the word is not found, we ask the user to check the spelling

#Now that we have setup everything, time to pass the word to the function and print it.
#Can you try it out?

import json

data = json.load(open("JSON file.json"))

def findWord(wordMeaning):
  if wordMeaning not in data:
    return "ERROR WORD NOT FOUND"
  return data[wordMeaning]

word = input("Which word's meaning do you want?\n").lower()
meaning = findWord(word)
print(f"\n{word.upper()}:")

for i in meaning:
    print(i,end="")

print("\n"*5)