import unittest
import numpy as np
from detect import generate

class TelemetryTests(unittest.TestCase):
    def test_shape_and_labels(self):
        x, y = generate()
        self.assertEqual(x.shape, (2000, 3))
        self.assertEqual(y.shape, (2000,))
        self.assertEqual(y.sum(), 100)
        self.assertTrue(np.all(x >= 0))

    def test_reproducibility(self):
        x, y = generate()
        a, b = generate()
        np.testing.assert_array_equal(x, a)
        np.testing.assert_array_equal(y, b)

if __name__ == "__main__":
    unittest.main()
