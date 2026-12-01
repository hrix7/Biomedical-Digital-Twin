import unittest,json,math
from pathlib import Path
import pipeline as p
class VenousMismatch(unittest.TestCase):
 def test_zero_control_and_independent_constant_flow_formula(self):
  c=json.loads(Path('config.json').read_text());flow=[80]*20;c.update(samples=20,calibration_samples=10)
  result=p.omitted_venous_pressure_probe(flow,c);zero=result['cases'][0]
  self.assertEqual((zero['estimated_R'],zero['estimated_C']),(c['true_R'],c['true_C']))
  self.assertEqual(zero['calibration_rmse_mmHg'],0);self.assertEqual(zero['holdout_rmse_mmHg'],0)
  pv=5.;r=c['true_R'];compliance=c['true_C'];dt=c['dt_seconds']
  truth=[pv+r*80+(80-pv-r*80)*math.exp(-(i+1)*dt/(r*compliance)) for i in range(20)]
  loss,rr,cc=p.calibration_grid(flow[:10],truth[:10],c)[0]
  case=result['cases'][1];self.assertEqual((case['estimated_R'],case['estimated_C']),(rr,cc))
  self.assertAlmostEqual(case['calibration_rmse_mmHg'],loss,places=12)
  self.assertAlmostEqual(case['holdout_rmse_mmHg'],p.rmse(p.simulate(rr,cc,flow,dt)[10:],truth[10:]),places=12)
