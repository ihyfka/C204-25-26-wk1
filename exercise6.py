sentence = input("Input sentence: ")

words = sentence.split()

reverse = [word[::-1] for word in words]
result = " ".join(reverse)

print(result) 