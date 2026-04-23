import unittest

# The logic function to be tested
def categorize_by_age(age):
    if 0 <= age <= 9:
        return "Child"
    elif 18 <= age <= 64:
        return "Adult"
    elif 65 <= age <= 150:
        return "Golden age"
    return "Invalid"

class TestSubtestAge(unittest.TestCase):

    def test_child_age(self):
        for age in range(0, 10):
            with self.subTest(age=age):
                result = categorize_by_age(age)
                # Print statement to match the format in the provided image
                print(f"{age} is considered as a child.")
                self.assertEqual(result, "Child")

    def test_adult_age(self):
        ages_to_test = [18, 25, 40, 64]
        for age in ages_to_test:
            with self.subTest(age=age):
                result = categorize_by_age(age)
                print(f"{age} is considered as an adult.")
                self.assertEqual(result, "Adult")

    def test_golden_age(self):
        ages_to_test = [65, 70, 100, 150]
        for age in ages_to_test:
            with self.subTest(age=age):
                result = categorize_by_age(age)
                print(f"{age} is considered as golden age.")
                self.assertEqual(result, "Golden age")

if __name__ == "__main__":
    # verbosity=2 ensures the test method name is printed
    unittest.main(verbosity=2)