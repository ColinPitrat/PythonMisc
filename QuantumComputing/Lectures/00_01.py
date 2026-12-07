#!/usr/bin/python3
# -*- coding: utf8 -*-"

import matplotlib.pyplot as plt
import numpy as np
from qutip import (Qobj, about, basis, coherent, coherent_dm, create, destroy,
                   expect, fock, fock_dm, mesolve, qeye, sigmax, sigmay,
                                      sigmaz, tensor, thermal_dm)

q_bra = Qobj([[1, 0]])
q_ket = Qobj([[1], [0]])

for q in [q_bra, q_ket]:
    print("q=", q)
    print("q.dims=", q.dims)
    print("q.shape=", q.shape)
    print("q.data=", q.data)
    print("q.full=", q.full())
    print("q.isherm=", q.isherm)
    print("q.type=", q.type)
    print("")

sy = Qobj([[0, -1j], [1j, 0]])  # the sigma-y Pauli operator
sz = Qobj([[1, 0], [0, -1]])  # the sigma-z Pauli operator

print("sy=", sy)
print("sz=", sz)

# some arithmetic with quantum objects

H = 1.0 * sz + 0.1 * sy
print("Qubit Hamiltonian:")
print("H=", H)
print("H.tr()=", H.tr())

# The hermitian conjugate
print("sy.dag() = ", sy.dag())

# Eigen energies
print("H.eigenenergies()=", H.eigenenergies())

# Fundamental basis states (Fock states of oscillator modes)

N = 2  # number of states in the Hilbert space
n = 1  # the state that will be occupied

print("basis(%s, %s) = %s" % (N, n, basis(N, n)))  # equivalent to fock(N, n)
print("fock(%s, %s) = %s" % (N, n, fock(N, n)))

N = 4  # number of states in the Hilbert space
n = 2  # the state that will be occupied
print("fock(%s, %s) = %s" % (N, n, fock(N, n)))

print("coherent(N=10, alpha=1.0) = ", coherent(N=10, alpha=1.0))

# a fock state as density matrix
print("fock_dm(5, 2) = ", fock_dm(5, 2))  # 5 = hilbert space size, 2 = state that is occupied

print("coherent_dm(N=8, alpha=1.0) = ", coherent_dm(N=8, alpha=1.0))

# thermal state
n = 1  # average number of thermal photons
print("thermal_dm(8, n) = ", thermal_dm(8, n))

print("sigmax() = ", sigmax())
print("sigmay() = ", sigmay())
print("sigmaz() = ", sigmaz())

#  annihilation operator

print("destroy(N=8) = ", destroy(N=8))  # N = number of fock states included in the Hilbert space

print("create(N=8) = ", create(N=8)) # equivalent to destroy(8).dag()
