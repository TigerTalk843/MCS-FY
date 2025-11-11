#Q1) Tower of Hanoi

def tower_of_hanoi(n, source, target, auxiliary):
    if n == 1:
        print(f"Move disk 1 from {source} to {target}")
        return
    tower_of_hanoi(n-1, source, auxiliary, target)
    print(f"Move disk {n} from {source} to {target}")
    tower_of_hanoi(n-1, auxiliary, target, source)

n = int(input("Enter number of disks: "))
tower_of_hanoi(n, 'A', 'C', 'B')



#Q2) Cryptarithmetic Problem — SEND + MORE = MONEY

import itertools

letters = ('S','E','N','D','M','O','R','Y')

for p in itertools.permutations(range(10), len(letters)):
    s = dict(zip(letters, p))
    if s['S']==0 or s['M']==0:
        continue
    SEND = s['S']*1000 + s['E']*100 + s['N']*10 + s['D']
    MORE = s['M']*1000 + s['O']*100 + s['R']*10 + s['E']
    MONEY = s['M']*10000 + s['O']*1000 + s['N']*100 + s['E']*10 + s['Y']
    if SEND + MORE == MONEY:
        print(f"{SEND} + {MORE} = {MONEY}")
        break

