word_count = dict()

inp = input("Enter sentence/paragraph to count words: ")

words = inp.split()

for word in words:
    word_count[word] = 0

for word in words:
    word_count[word] += 1

for key, value in word_count.items():
    print(f"The word {key} was found {value} times.")