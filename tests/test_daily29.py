import unittest
import pipeline as p
class ResidualSegments(unittest.TestCase):
 def test_odd_length_nonoverlapping_calibration_halves(self):
  a=[1,3,4,4,4];b=[0]*5
  out=p.calibration_residual_segments(a,b)['segments']
  self.assertEqual([(v['start_index'],v['end_index_exclusive'],v['samples']) for v in out],[(0,2,2),(2,5,3)])
  self.assertEqual([v['mean_observed_minus_predicted_mmHg'] for v in out],[2,4])
  self.assertEqual(out[1]['centered_lag1_ratio'],None)
 def test_small_and_invalid(self):
  self.assertEqual(p.calibration_residual_segments([0],[0])['segments'],[])
  self.assertEqual(len(p.calibration_residual_segments([0,1],[0,0])['segments']),2)
  with self.assertRaises(ValueError):p.calibration_residual_segments([0],[0,1])
