import unittest

class TestSum(unittest.TestCase):

    def test_sum(self):
        self.assertEqual(sum([1, 2, 3]), 6, "Should be 6")

    def test_sum_tuple(self):
        self.assertEqual(sum((1, 2, 2)), 6, "Should be 6")

if __name__ == "__main__":
    unittest.main()

"""
Test Results:

When I ran the program, the unittest framework executed two tests.
The first test passed because the sum of the list [1, 2, 3] equals 6.
The second test failed because the sum of the tuple (1, 2, 2) is actually 5, not 6.
The output showed one passing test and one failing test, which demonstrates that
unittest checks whether the actual results match the expected results and identifies
which tests need to be corrected.
"""