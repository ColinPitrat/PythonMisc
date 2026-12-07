import unittest
import bandit_simple



class TestFactorielle(unittest.TestCase):

   # TODO: nombre negatif ? Flottant ? String ? ...
   def test_factorielle_0_egal_1(self):
      self.assertEqual(1, bandit_simple.factorielle(0))

   def test_factorielle_1_egal_1(self):
      self.assertEqual(1, bandit_simple.factorielle(1))

   def test_factorielle_2_egal_2(self):
      self.assertEqual(2, bandit_simple.factorielle(2))

   def test_factorielle_3_egal_6(self):
      self.assertEqual(6, bandit_simple.factorielle(3))

   def test_factorielle_10_egal_3628800(self):
      self.assertEqual(3628800, bandit_simple.factorielle(10))



class TestCombinaisons(unittest.TestCase):

   def setUp(self):
      self.max_n = 100

   # TODO: nombre negatif ? Flottant ? String ? ...
   # TODO: k > n, k < 0 ...
   def test_combinaison_n_0_egal_1(self):
      for n in range(0, self.max_n):
         self.assertEqual(1, bandit_simple.combinaison(n, 0))

   def test_combinaison_n_n_egal_1(self):
      for n in range(0, self.max_n):
         self.assertEqual(1, bandit_simple.combinaison(n, n))

   def test_combinaison_n_1_egal_n(self):
      # Faux pour n = 0
      for n in range(1, self.max_n):
         self.assertEqual(n, bandit_simple.combinaison(n, 1))

   def test_combinaison_n_nminus1_egal_n(self):
      # Faux pour n = 0
      for n in range(1, self.max_n):
         self.assertEqual(n, bandit_simple.combinaison(n, n-1))

   def test_combinaison_n_k_egal_combinaison_n_nmoinsk(self):
      for n in range(1, self.max_n):
         # On pourrait couper a (n+1)/2 mais peu importe pour des tests ...
         for k in range(0, n+1):
            self.assertEqual(bandit_simple.combinaison(n, k), bandit_simple.combinaison(n, n-k))

   def test_somme_pour_k_combinaisons_n_k_egal_2_puissance_n(self):
      for n in range(1, self.max_n):
         s = 0
         for k in range(0, n+1):
            s += bandit_simple.combinaison(n, k)
         self.assertEqual(2**n, s)

   def test_combinaison_n_nplus1_egal_0(self):
      for n in range(0, self.max_n):
         self.assertEqual(0, bandit_simple.combinaison(n, n+1))

   def test_combinaison_n_moins1_egal_0(self):
      for n in range(0, self.max_n):
         self.assertEqual(0, bandit_simple.combinaison(n, -1))

   def test_combinaison_avec_un_coefficient_negatif_egal_0(self):
      for n in range(-self.max_n, self.max_n):
         for p in range(-self.max_n, 0):
            self.assertEqual(0, bandit_simple.combinaison(n, p))
      # Ici encore on duplique les tests, mais on se simplifie la vie ...
      for n in range(-self.max_n, 0):
         for p in range(-self.max_n, self.max_n):
            self.assertEqual(0, bandit_simple.combinaison(n, p))



if __name__ == '__main__':
   unittest.main()
