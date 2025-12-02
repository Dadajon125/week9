def reverse_words(sentence):
    parts = sentence.split("  ")
    reversed_parts = [word [:: -1] for word in parts]
    return " ".join(reversed_parts)

print(reverse_words("Hello World"))
print(reverse_words("Python is fun!"))
print(reverse_words("This is a  test   with   multiple spaces"))
print(reverse_words("s'teL    ecitcarp"))