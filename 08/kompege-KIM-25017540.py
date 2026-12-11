# kompege-KIM-25017540
from itertools import product
alphabet = "ABCDE"
vowels = "AE"
consonants = "BCD"
counter = 0
for x in product(alphabet, repeat=4):
    conditions = [
        x[-1] in consonants,
        (x[1] in "ABC") and (x[0] != x[1]),
        ((x[2] in consonants) and (x[0] in vowels)) or
            ((x[2] in vowels) and (x[0] in consonants)),
    ]
    if all(conditions):
        counter += 1

print(counter)