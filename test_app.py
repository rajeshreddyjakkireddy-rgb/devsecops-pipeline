
import unittest
from app import welcome, health_check

class TestApp(unittest.TestCase):

    def test_welcome(self):
        result = welcome("Rajesh")
        self.assertEqual(
            result,
            "Welcome to DevSecOps, Rajesh!"
        )

    def test_health_check(self):
        result = health_check()
        self.assertEqual(
            result,
            "Application is running successfully!"
        )

if __name__ == "__main__":
    unittest.main()
