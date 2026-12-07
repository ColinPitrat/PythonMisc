#!/usr/bin/python
# -*- coding: utf8 -*-"

import random
import argparse

parser = argparse.ArgumentParser(
        prog='MontyHall',
        description='Simulate the monty hall problem',
        epilog='So, yes, you should change!')

parser.add_argument('-r', '--rounds', type=int, default=100000)
parser.add_argument('-d', '--doors', type=int, default=3)

args = parser.parse_args()

sticker = 0
changer = 0

print("Simulating %s rounds with %s doors" % (args.rounds, args.doors))

for i in range(args.rounds):
    price = random.randint(1, args.doors)
    chosen = random.randint(1, args.doors)
    # If chosen == price, the host reveals all the empty doors but one.
    # Sticker wins and changer loses.
    if chosen == price:
        sticker += 1
    # Otherwise, the host reveals all the empty doors that were not chosen.
    # Sticker loses and changer wins.
    else:
        changer += 1

print("Changer: %s/%s = %s%% wins" % (changer, args.rounds, 100*changer/args.rounds))
print("Sticker: %s/%s = %s%% wins" % (sticker, args.rounds, 100*sticker/args.rounds))
