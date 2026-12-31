import unittest

from brain_executor import sizes
from brain_executor.eeg_check import BASE
from brain_executor.run import scenario_values


class TestSizes(unittest.TestCase):
    def test_sizes_keep_the_direction_and_repeat_the_scenario(self):
        rest = scenario_values(BASE)
        for name in sizes.MECHANISMS:
            key, values = sizes.changed(name)
            self.assertEqual(values[sizes.SIZES.index(sizes.SCENARIO_SIZE)], scenario_values(name, BASE)[key])
            shares = [100 * (v / rest[key] - 1) for v in values]
            for share, size in zip(shares, sizes.SIZES):
                self.assertAlmostEqual(abs(share), size)
            self.assertEqual(len({s > 0 for s in shares}), 1)


if __name__ == "__main__":
    unittest.main()
