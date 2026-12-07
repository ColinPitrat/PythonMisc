
def factorielle(n):
   result = 1
   for i in range(2, n+1):
      result *= i
   return result

def combinaison(n, p):
   if p > n or p < 0:
      return 0
   return factorielle(n)/(factorielle(p)*factorielle(n-p))
