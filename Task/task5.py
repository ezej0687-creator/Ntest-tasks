vowels = "aeiou"
user_input = input("Enter Name: ").lower()
vowel = set()
for letter in user_input:
    if letter in vowels:
        vowel.add(letter)
for letters in vowel:
    print(letters)
    
print()    

for word in user_input:
    if word in vowels:
        print(word)