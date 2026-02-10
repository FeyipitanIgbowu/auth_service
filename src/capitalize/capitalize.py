def capitalize(string):
    return ' '.join(word.capitalize() for word in string.split())

print(capitalize("hello"))
print(capitalize("this is a tree"))
print(capitalize("my name is feyi"))
print(capitalize("My name is makaveli"))