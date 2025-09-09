
# Write a program to check how many times a character is repeated in a word?

word = input("Enter a word: ")

letter = input(" Enter a letter: ")
x = 0

sum = 0

while(x < len(word)):
    if(word[x] == letter):
       sum += 1
       
    x += 1

print(letter, "appears ", sum)