#!/usr/bin/python

def factorielle(n):
   result = 1
   for i in range(2, n+1):
      result *= i
   return result

def combi(n, m):
   return factorielle(n)/(factorielle(m) * factorielle(n-m))

def test_factorielle():
   for n in range(0, 10):
      print("%s! = %s" % (n, factorielle(n)))

def test_combi():
   for n in range(0, 10):
      for p in range(0, n+1):
         print("C_%s_%s = %s" % (n, p, combi(n, p)))

for n in range(1, 100):
   for m in range(0, n+1):
      s = 0
      for k in range(0, n+1):
         pi = 1.0*k/n
         pe = 1.0*m/n
         Cnk = combi(n, k)
         Cnm = combi(n, m)
         p = Cnk*pe**k*(1-pe)**(n-k)
         s += p
         print("P(pi = %s/%s = %s | pe = %s/%s = %s) = %s" % (k, n, pi, m, n, pe, p))
      print("Sum = %s" % s)
      print("")
