import unittest
import pipeline as p

class GridBoundaryTests(unittest.TestCase):
    def grid(self):
        return [(float((r-2)**2+(c-20)**2),r,c) for r in (1,2,3) for c in (10,20,30)]
    def test_independent_interior_quadratic(self):
        result=p.exact_grid_minimizers(self.grid())
        self.assertEqual(result['parameter_pairs'],[{'R':2,'C':20}])
        self.assertEqual(result['sampled_bounds'],{'R':{'minimum':1,'maximum':3},'C':{'minimum':10,'maximum':30}})
        self.assertEqual(result['boundary_contact'],{'R':{'minimum':False,'maximum':False},'C':{'minimum':False,'maximum':False}})
        self.assertTrue(result['all_minimizers_interior'])
    def test_edge_contact_detects_truncated_quadratic(self):
        # Unconstrained R optimum is 0, outside this sampled grid.
        grid=[(r*r+(c-20)**2,r,c) for r in (1,2,3) for c in (10,20,30)]
        result=p.exact_grid_minimizers(grid)
        self.assertEqual(result['parameter_pairs'],[{'R':1,'C':20}])
        self.assertTrue(result['boundary_contact']['R']['minimum'])
        self.assertFalse(result['boundary_contact']['R']['maximum'])
        self.assertFalse(result['all_minimizers_interior'])
    def test_all_ties_including_nonselected_edge_are_checked(self):
        grid=self.grid();grid=[(0 if (r,c) in [(2,20),(3,30)] else loss,r,c) for loss,r,c in grid]
        result=p.exact_grid_minimizers(grid)
        self.assertEqual(result['count'],2)
        self.assertTrue(result['boundary_contact']['R']['maximum'])
        self.assertTrue(result['boundary_contact']['C']['maximum'])
        self.assertFalse(result['all_minimizers_interior'])
        self.assertEqual(result,p.exact_grid_minimizers(list(reversed(grid))))
    def test_singleton_and_sparse_grid_bounds_are_sampled(self):
        result=p.exact_grid_minimizers([(0,2,3)])
        self.assertEqual(result['boundary_contact'],{'R':{'minimum':True,'maximum':True},'C':{'minimum':True,'maximum':True}})
        self.assertFalse(result['all_minimizers_interior'])
        self.assertEqual(p.exact_grid_minimizers([(1,1,10),(0,2,20),(1,3,30)])['all_minimizers_interior'],True)
