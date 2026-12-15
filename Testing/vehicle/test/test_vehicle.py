from unittest import TestCase, main

from project.vehicle import Vehicle


class MammalTests(TestCase):
    fuel = 30.5
    hp = 203.4

    def setUp(self):
        self.vehicle = Vehicle(self.fuel, self.hp)

    def test_init(self):
       self.assertEqual(self.fuel, self.vehicle.fuel)
       self.assertEqual(self.hp, self.vehicle.horse_power)
       self.assertEqual(self.fuel, self.vehicle.capacity)
       self.assertEqual(1.25, self.vehicle.fuel_consumption)

    def test_drive(self):
        self.vehicle.drive(12)
        self.assertEqual(15.5, self.vehicle.fuel)

    def test_drive_raises_error(self):
        with self.assertRaises(Exception) as ex:
            self.vehicle.drive(50)
        self.assertEqual("Not enough fuel", str(ex.exception))

    def test_refuel(self):
        self.vehicle.fuel = 1
        self.vehicle.refuel(10)
        self.assertEqual(11, self.vehicle.fuel)

    def test_refuel_raises_error(self):
        with self.assertRaises(Exception) as ex:
            self.vehicle.refuel(10)
        self.assertEqual("Too much fuel", str(ex.exception))

    def test_str(self):
        result = f"The vehicle has {self.hp} " \
               f"horse power with {self.fuel} fuel left and 1.25 fuel consumption"
        self.assertEqual(result, str(self.vehicle))
if __name__ == "__main__":
    main()