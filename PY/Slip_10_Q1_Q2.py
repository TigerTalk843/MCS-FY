#1) Cryptarithmetic Problem — TWO + TWO = FOUR

#We’ll use itertools.permutations to assign digits to letters.

import itertools

letters = ('T','W','O','F','U','R')
for p in itertools.permutations(range(10), len(letters)):
    s = dict(zip(letters, p))
    if s['T'] == 0 or s['F'] == 0:   # no leading zero
        continue
    TWO = s['T']*100 + s['W']*10 + s['O']
    FOUR = s['F']*1000 + s['O']*100 + s['U']*10 + s['R']
    if TWO + TWO == FOUR:
        print(f"{TWO} + {TWO} = {FOUR}")
        break




#Q2) Simple Chatbot

def chatbot():
    print("Hi! I'm a chatbot. Type 'bye' to exit.")
    while True:
        msg = input("You: ").lower()
        if 'name' in msg:
            print("Bot: I'm your college chatbot.")
        elif 'college' in msg:
            print("Bot: JSPM's Rajarshi Shahu College of Engineering.")
        elif 'course' in msg:
            print("Bot: I'm trained to answer about AI slips.")
        elif 'bye' in msg:
            print("Bot: Bye! Have a great day.")
            break
        else:
            print("Bot: Sorry, I don't understand that.")

chatbot()