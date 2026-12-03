import unittest
import pipeline as p
class GridTies(unittest.TestCase):
 def test_all_exact_ties_and_order_independence(self):
  grid=[(1,3,4),(0,2,4),(0,1,5),(1e-15,1,4)]
  r=p.exact_grid_minimizers(grid)
  self.assertEqual(r['count'],2);self.assertEqual(r['parameter_pairs'],[dict(R=1,C=5),dict(R=2,C=4)])
  self.assertEqual(r,p.exact_grid_minimizers(list(reversed(grid))))
  self.assertEqual(p.exact_grid_minimizers([(0,1,1)])['count'],1)
  with self.assertRaises(ValueError):p.exact_grid_minimizers([(0,1,1),(0,1,1)])
