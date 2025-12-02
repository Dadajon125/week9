def are_anagrams(string1, string2):
    a =  string1.lower()
    b = string2.lower()

    clean_list1 = []
    clean_list2 = []
    for character in a:
        if 'a' <= character <= 'z':
            clean_list1.append(character)
    for character in b:
        if 'b' <= character <= 'z':
            clean_list2.append(character)

    clean_list1.sort()
    clean_list2.sort()
    return clean_list1 == clean_list2

print(are_anagrams("Listen", "Silent"))
print(are_anagrams("The Morse Code", "Here come dots"))
print(are_anagrams("Astronomer", "Moon starer"))
print(are_anagrams("Hello", "World"))
print(are_anagrams("Dormitory", "Dirty room."))