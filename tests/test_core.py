import unittest

from fizbuz.core import fizzbuzz_sequence, fizzbuzz_value


class FizzBuzzValueTests(unittest.TestCase):
    def test_multiples_of_3_return_fizz(self):
        for n in (3, 6, 9, 12, 18, 21, -3, -6):
            with self.subTest(n=n):
                self.assertEqual(fizzbuzz_value(n), "Fizz")

    def test_multiples_of_5_return_buzz(self):
        for n in (5, 10, 20, 25, -5, -10):
            with self.subTest(n=n):
                self.assertEqual(fizzbuzz_value(n), "Buzz")

    def test_multiples_of_15_return_fizzbuzz(self):
        for n in (15, 30, 45, 60, -15, -30):
            with self.subTest(n=n):
                self.assertEqual(fizzbuzz_value(n), "FizzBuzz")

    def test_plain_numbers_return_the_number(self):
        for n in (1, 2, 4, 7, 8, 11, 13, 14, 16, 97):
            with self.subTest(n=n):
                self.assertEqual(fizzbuzz_value(n), n)

    def test_boundary_cases(self):
        self.assertEqual(fizzbuzz_value(0), "FizzBuzz")
        self.assertEqual(fizzbuzz_value(1), 1)
        self.assertEqual(fizzbuzz_value(-1), -1)
        self.assertEqual(fizzbuzz_value(-2), -2)
        self.assertEqual(fizzbuzz_value(-15), "FizzBuzz")


class FizzBuzzSequenceTests(unittest.TestCase):
    def test_sequence_one_to_fifteen(self):
        self.assertEqual(
            list(fizzbuzz_sequence(1, 15)),
            [
                1,
                2,
                "Fizz",
                4,
                "Buzz",
                "Fizz",
                7,
                8,
                "Fizz",
                "Buzz",
                11,
                "Fizz",
                13,
                14,
                "FizzBuzz",
            ],
        )

    def test_single_element_sequence(self):
        self.assertEqual(list(fizzbuzz_sequence(3, 3)), ["Fizz"])
        self.assertEqual(list(fizzbuzz_sequence(0, 0)), ["FizzBuzz"])

    def test_negative_range(self):
        self.assertEqual(
            list(fizzbuzz_sequence(-3, -1)),
            ["Fizz", -2, -1],
        )

    def test_inverted_range_raises(self):
        with self.assertRaises(ValueError):
            list(fizzbuzz_sequence(5, 1))


if __name__ == "__main__":
    unittest.main()
