vowels = "aeiouAEIOU"
user_input = input("Enter Name: ")

if vowels == user_input:
    vowels += user_input
    print(len(vowels))