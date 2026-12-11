
file = open("sample.txt", "r")

text = file.read()
file.close()

words = text.split()
lines = text.splitlines()
characters = len(text)

print("Number of words:", len(words))
print("Number of lines:", len(lines))
print("Number of characters:", characters)
