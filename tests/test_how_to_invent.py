import unittest
from how_to_invent.core import get_protocol, create_invention, validate_invention, Invention

class TestProtocol(unittest.TestCase):
    def test_protocol_exists(self):
        p = get_protocol()
        self.assertEqual(len(p["steps"]), 6)
        self.assertTrue(len(p["amplifiers"]) >= 5)
        self.assertTrue(len(p["principles"]) >= 5)

    def test_validate_complete(self):
        inv = Invention(
            name="test", frustration="X", user="Y", current_hack="Z",
            flipped_assumption="A", prototype="B", measure="C")
        issues = validate_invention(inv)
        self.assertEqual(len(issues), 0)

    def test_validate_incomplete(self):
        inv = Invention(name="test", frustration="", user="", current_hack="",
                        flipped_assumption="", prototype="", measure="")
        issues = validate_invention(inv)
        self.assertEqual(len(issues), 6)

    def test_validate_partial(self):
        inv = Invention(name="test", frustration="X", user="Y", current_hack="",
                        flipped_assumption="", prototype="", measure="")
        issues = validate_invention(inv)
        self.assertEqual(len(issues), 4)

class TestCLI(unittest.TestCase):
    def test_protocol(self):
        from how_to_invent.cli import main
        main(["protocol"])

    def test_example(self):
        from how_to_invent.cli import main
        main(["example"])

    def test_validate(self):
        from how_to_invent.cli import main
        main(["validate", "test-idea", "--frustration", "X"])

if __name__ == "__main__":
    unittest.main()
