import unittest
from decimal import Decimal,localcontext
import pipeline as p
class RampScaling(unittest.TestCase):
 def test_representable_ramp_survives_underflowing_intermediate(self):
  # Tiny x: the omitted next term is <1e-200 relative to the leading integral.
  value=p.ramp_pressure(1e-200,1,1,initial=0,q0=0,slope=1e300)
  with localcontext() as ctx:
   ctx.prec=80;expected=float(Decimal('0.5')*Decimal('1e300')*Decimal('1e-200')**2)
  self.assertGreater(value,0);self.assertAlmostEqual(value/expected,1,places=14)
 def test_constant_forcing_gain_preserved_before_resistance_scaling(self):
  value=p.ramp_pressure(1e-200,1e200,1e-200,initial=0,q0=1e-200,slope=0)
  self.assertGreater(value,0);self.assertAlmostEqual(value/1e-200,1,places=14)
