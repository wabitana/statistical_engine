import unittest
import math
from src.stat_engine import StatEngine

class TestStatEngine(unittest.TestCase):

    def test_mean_and_median_odd(self):
        engine = StatEngine([1, 5, 3])
        self.assertEqual(engine.get_mean(), 3.0)
        self.assertEqual(engine.get_median(), 3.0) # Sorted: 1, 3, 5 -> mid is 3

    def test_mean_and_median_even(self):
        engine = StatEngine([1, 5, 3, 7])
        self.assertEqual(engine.get_mean(), 4.0)
        self.assertEqual(engine.get_median(), 4.0) # Sorted: 1, 3, 5, 7 -> mid of 3 and 5

    def test_empty_list_handling(self):
        with self.assertRaises(ValueError):
            StatEngine([])
        with self.assertRaises(ValueError):
            StatEngine([None, None]) # Empty after cleaning

    def test_mixed_type_handling(self):
        # Should gracefully cast '3' and drop None
        engine = StatEngine([1, '3', None, 5])
        self.assertEqual(engine.get_mean(), 3.0)
        
        # Should raise TypeError on uncastable string
        with self.assertRaises(TypeError):
            StatEngine([1, "apple", 3])

    def test_standard_deviation_accuracy(self):
        engine = StatEngine([2, 4, 4, 4, 5, 5, 7, 9])
        # Population Variance is 4.0, Pop Std Dev is 2.0
        self.assertEqual(engine.get_variance(is_sample=False), 4.0)
        self.assertEqual(engine.get_standard_deviation(is_sample=False), 2.0)
        
        # Sample Variance is 32/7 = 4.5714...
        self.assertAlmostEqual(engine.get_variance(is_sample=True), 4.57142857)

    def test_mode_all_unique(self):
        engine = StatEngine([1, 2, 3, 4])
        self.assertEqual(engine.get_mode(), "All values are unique")

    def test_mode_multimodal(self):
        engine = StatEngine([1, 1, 2, 3, 3, 4])
        self.assertEqual(engine.get_mode(), [1.0, 3.0])

if __name__ == '__main__':
    unittest.main()