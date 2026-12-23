"""Boundary, sign, future-leakage and censoring tests on generated inputs."""
import sys
import unittest
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import signal_side as a
import motion as m
import tracks
import run


class Checks(unittest.TestCase):
    def test_direction(self):
        x = np.zeros((121,2))
        x[60,0],x[61,1] = 1.,1.
        self.assertAlmostEqual(a.delay(x), 1e6/120000)
        self.assertAlmostEqual(a.delay(x[:,::-1]), -1e6/120000)

    def test_echo(self):
        self.assertTrue(a.echo([1,2,3],[1.02,2.02,3.021]))
        self.assertFalse(a.echo([1,2,3],[1.02,2.02,3.022]))
        self.assertFalse(a.echo([1,2,3],[1.020,1.0201,3.02]))

    def test_roll(self):
        h = np.array([0.,1.,0.])
        self.assertEqual(a.classify(10,h,.5)[1],0)
        self.assertEqual(a.classify(10,h,1.)[1],1)
        self.assertEqual(a.classify(10,h,-1.)[1],-1)
        self.assertEqual(a.classify(25,h,1.)[1],0)
        self.assertEqual(a.classify(11,h,1.,0)[1],1)

    def test_wrap(self):
        self.assertAlmostEqual(m.wrap(-179-179),2)
        self.assertAlmostEqual(m.wrap(179+179),-2)
        self.assertAlmostEqual(m.loss(179,-179),4)

    def test_blind(self):
        p = np.array([-6,-3,-1,0,1,3,6])
        np.testing.assert_equal(m.reversal(p),(m.correction(p,1)+m.correction(p,-1))/2)
        np.testing.assert_equal(m.correction(p,-1),-m.correction(-p,1))

    def test_history_time(self):
        mdata = {k: np.zeros(400) for k in ["head","p","pitch","roll"]}
        prev, h = m.history(mdata,200)
        for x in mdata.values():
            x[211:] = np.nan
        after, z = m.history(mdata,200)
        np.testing.assert_equal(prev,after)
        self.assertEqual(h,z)
        self.assertTrue(np.isnan(m.heading(mdata,260)))

    def test_reserve_before_censor(self):
        d = {k:np.zeros(310) for k in ["head","p","pitch","roll"]}
        d["head"][259] = np.nan
        trials, counts = m.collect([a.Mark(j,"","",False,t,2,0.,())
                                   for j,t in enumerate((20.,22.))],d)
        self.assertEqual(trials,[])
        self.assertEqual(counts["spacing"],1)
        self.assertEqual(counts["later"],1)

    def test_partner_geometry(self):
        p = np.array([[-20.,0.],[-10,0],[0,0],[-10,90],[0,100]])
        for mirror in (1.,-1.):
            xy = p*[1.,mirror]
            self.assertEqual(tracks.paired_prediction(xy,5)[1]["conditional"],5*mirror)
            self.assertEqual(tracks.paired_prediction(xy,4)[1]["conditional"],0)
            self.assertEqual(tracks.paired_prediction(xy,2)[0],"prefix")
            self.assertEqual(tracks.paired_prediction(xy,5,2.)[0],"ambiguous_separation")
            self.assertEqual(tracks.paired_prediction(xy,5,3.)[0],"slow")

    def test_rotation(self):
        u = np.array([-1,1])
        ref = run.rotation(np.zeros(2),-5*u,u,5*u,[np.arange(2)])
        self.assertEqual(ref["upper"],.5)


if __name__ == "__main__":
    unittest.main()
