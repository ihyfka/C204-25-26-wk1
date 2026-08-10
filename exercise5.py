def wordFrequency(sentence):
    words = sentence.split()
    frequency = {}
    
    for word in words:
        frequency[word] = frequency.get(word, 0) + 1
    
    return frequency


example = wordFrequency("to be or not to be")
print(example) 