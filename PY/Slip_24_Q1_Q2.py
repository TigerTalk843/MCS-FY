#Q1) Sort Sentence in Alphabetical Order

sentence = input("Enter a sentence: ")
words = sentence.split()
words.sort()
print("Sorted sentence:", " ".join(words))



#Q2) Cryptarithmetic Problem — CROSS + ROADS = DANGER

import itertools

letters = ('C','R','O','S','A','D','N','G','E')

for p in itertools.permutations(range(10), len(letters)):
    s = dict(zip(letters, p))
    if s['C']==0 or s['R']==0 or s['D']==0:
        continue
    CROSS = s['C']*10000 + s['R']*1000 + s['O']*100 + s['S']*10 + s['S']
    ROADS = s['R']*10000 + s['O']*1000 + s['A']*100 + s['D']*10 + s['S']
    DANGER = s['D']*100000 + s['A']*10000 + s['N']*1000 + s['G']*100 + s['E']*10 + s['R']
    if CROSS + ROADS == DANGER:
        print(f"{CROSS} + {ROADS} = {DANGER}")
        break
