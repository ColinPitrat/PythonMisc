#!/usr/bin/python
# -*- coding: utf8 -*-"

# Show the limits of RANDU
# https://en.wikipedia.org/wiki/RANDU

import matplotlib.pyplot as plt

n_points = 30000
seed = 0


state = 0

def randu_seed(s):
    global state
    state = s

def randu():
    global state
    state = (65539*state) % (2**31)
    return state

# There's no obvious problem if we take all xs, then all ys, then all zs.
def sequential():
    xs = [randu() for i in range(0, n_points)]
    ys = [randu() for i in range(0, n_points)]
    zs = [randu() for i in range(0, n_points)]
    return xs, ys, zs

# But if we repeatedly take x then y then z, the points all end-up on 15 planes.
def parallel():
    xs, ys, zs = [], [], []
    for i in range(n_points):
        xs.append(randu())
        ys.append(randu())
        zs.append(randu())
    return xs, ys, zs

randu_seed(seed)

xs, ys, zs = sequential()

fig = plt.figure()
ax = fig.add_subplot(projection='3d')
ax.scatter(xs, ys, zs)

plt.show()
