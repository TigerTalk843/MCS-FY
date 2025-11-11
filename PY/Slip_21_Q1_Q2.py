#Q1) Remove Punctuations from a String

punctuations = '''!()-[]{};:'"\,<>./?@#$%^&*_~'''
text = input("Enter a string: ")
no_punct = ""

for ch in text:
    if ch not in punctuations:
        no_punct += ch

print("String without punctuations:", no_punct)




#Q2) Cryptarithmetic Problem — GO + TO = OUT

import itertools

letters = ('G','O','T','U')
for p in itertools.permutations(range(10), len(letters)):
    s = dict(zip(letters, p))
    if s['G'] == 0 or s['T'] == 0 or s['O'] == 0:
        continue
    GO = s['G']*10 + s['O']
    TO = s['T']*10 + s['O']
    OUT = s['O']*100 + s['U']*10 + s['T']
    if GO + TO == OUT:
        print(f"{GO} + {TO} = {OUT}")
        break
