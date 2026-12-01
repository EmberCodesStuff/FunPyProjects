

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
