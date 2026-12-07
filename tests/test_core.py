import unittest, core
class T(unittest.TestCase):
    def test_ok(self):
        self.assertEqual(core.optimal_part_mb(50), 8); self.assertGreaterEqual(core.optimal_part_mb(1000), 103)
if __name__=='__main__': unittest.main()
