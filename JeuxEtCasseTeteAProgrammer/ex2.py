#!/usr/bin/python3
# -*- coding: utf8 -*-"

def read_type(message, constr):
    value = None
    while value is None:
        try:
            value = constr(input(message))
        except:
            pass
    return value

def next(x, a):
    v = (x + a)**8
    return v - int(v)

# Get the input values from the user
start = 2
while start < 0 or start > 1:
    start = read_type("Valeur de départ (entre 0 et 1): ", float)

a = read_type("Valeur à ajouter dans le PRNG: ", float)

num_samples = read_type("Nombre d'échantillons: ", int)
num_buckets = read_type("Nombre d'intervalles: ", int)

delta = 1.0/num_buckets

stats = [0]*num_buckets

# Compute num_samples values using the PRNG and put them in buckets
x = start
for i in range(num_samples):
    if i < 10:
        print("  -> %s" % x)
    x = next(x, a)
    bucket = int(x / delta)
    stats[bucket] += 1

# Display the result
print("Distribution: ")
low = 0.0
for n in stats:
    print(" - between %.2f and %.2f: %s" % (low, low+delta, n))
    low += delta
