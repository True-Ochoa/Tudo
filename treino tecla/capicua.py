original = input()
reverso = original[::-1]
original = int(original)
reverso = int(reverso)

while original != reverso:
    original += 1
    original = str(original)
    reverso = original[::-1]
    original = int(original)
    reverso = int(reverso)

print(reverso)