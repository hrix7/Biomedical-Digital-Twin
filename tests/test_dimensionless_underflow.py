import math,unittest
from decimal import Decimal,localcontext
import pipeline as p
class DimensionlessUnderflow(unittest.TestCase):
 def test_zero_float_ratio_has_representable_step_and_ramp(self):
  self.assertEqual(1e-200/1e200,0)
  self.assertAlmostEqual(p.simulate(1e200,1,[1e200],1e-200,initial=0)[0],1,places=14)
  result=p.ramp_pressure(1e-200,1e200,1,initial=0,q0=0,slope=1e300)
  self.assertGreater(result,0);self.assertAlmostEqual(result/5e-101,1,places=14)
 def test_series_matches_independent_high_precision_exponential(self):
  with localcontext() as ctx:
   ctx.prec=80
   for text in ('0.00000001','0.0001','0.000999999'):
    x=Decimal(text);expected1=(1-(-x).exp())/x;expected2=(x-1+(-x).exp())/(x*x)
    a,b=p.small_step_factors(float(x))
    self.assertAlmostEqual(a,float(expected1),places=15);self.assertAlmostEqual(b,float(expected2),places=15)
 def test_scaled_divisor_prevents_intermediate_loss(self):
  self.assertAlmostEqual(p.finite_product(1e-200,1e-200,divisor=1e-300)/1e-100,1,places=14)
  self.assertAlmostEqual(p.finite_product(1e200,1e200,divisor=1e300)/1e100,1,places=14)
  for value in (0,True,float('inf'),float('nan')):
   with self.assertRaises(ValueError):p.finite_product(1,divisor=value)
