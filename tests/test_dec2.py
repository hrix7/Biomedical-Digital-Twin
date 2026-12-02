import unittest
import pipeline as p
class Domain(unittest.TestCase):
 def test_rmse_measurement_domain(self):
  for a,b in [([True],[0]),(['1'],[0]),([0],[None])]:
   with self.assertRaises(ValueError):p.rmse(a,b)
  self.assertAlmostEqual(p.rmse([0,0],[3,4]),(12.5)**.5)
  self.assertEqual(p.rmse([1e308],[0]),1e308)
