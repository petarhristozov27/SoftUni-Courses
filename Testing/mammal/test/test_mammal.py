from unittest import TestCase, main

from project.mammal import Mammal


class MammalTests(TestCase):
    def setUp(self):
        self.mammal = Mammal("Tommy", "Dog", "wof wof")

    def test_init(self):
        self.assertEqual("Tommy", self.mammal.name)
        self.assertEqual("Dog", self.mammal.type)
        self.assertEqual("wof wof", self.mammal.sound)
        self.assertEqual("animals", self.mammal._Mammal__kingdom)

    def test_make__sound(self):
        result = self.mammal.make_sound()
        self.assertEqual("Tommy makes wof wof", result)

    def test_get_kingdom(self):
        result = self.mammal.get_kingdom()
        self.assertEqual("animals", result)

    def test_return_info(self):
        result = self.mammal.info()
        self.assertEqual("Tommy is of type Dog", result)
if __name__ == "__main__":
    main()
