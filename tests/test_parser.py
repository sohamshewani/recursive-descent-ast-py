```python
# test_parser.py
import unittest
from parser import parse, Error

class TestParser(unittest.TestCase):
    def test_parse(self):
        input_str = "if x > 5 then print(x)" # Example input string
        ast = None
        error = Error()
        parse(input_str.encode(), byref(ast), byref(error))
        self.assertIsNotNone(ast)
        self.assertIsNone(error.message)

    def test_error_handling(self):
        input_str = "invalid syntax" # Intentionally invalid input
        ast = None
        error = Error()
        parse(input_str.encode(), byref(ast), byref(error))
        self.assertIsNone(ast)
        self.assertIsNotNone(error.message)

if __name__ == '__main__':
    unittest.main()
