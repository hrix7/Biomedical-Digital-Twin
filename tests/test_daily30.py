import unittest
import pipeline as p
class GridDomain(unittest.TestCase):
 def config(self):return dict(dt_seconds=.02,resistance_grid=[1],compliance_grid=[1])
 def test_each_invalid_grid_rejected_before_ranking(self):
  for key in ('resistance_grid','compliance_grid'):
   for values in ([],[1,1],[True],[0],[-1],[float('nan')],[float('inf')],['1']):
    with self.assertRaises(ValueError):p.calibration_grid([1],[1],{**self.config(),key:values})
 def test_invalid_measurements_and_timestep(self):
  for a,b in [([True],[1]),([1],[False]),(['1'],[1])]:
   with self.assertRaises(ValueError):p.calibration_grid(a,b,self.config())
  for dt in (True,0,-1,float('nan'),'0.02'):
   with self.assertRaises(ValueError):p.calibration_grid([1],[1],{**self.config(),'dt_seconds':dt})
 def test_unique_tuple_grid_is_supported(self):
  self.assertEqual(len(p.calibration_grid([1],[1],{**self.config(),'resistance_grid':(1,2)})),2)
