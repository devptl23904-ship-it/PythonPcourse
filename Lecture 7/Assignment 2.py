
class Car:
    def __init__(self, registration_number, maximum_speed):
        self.registration_number = registration_number
        self.maximum_speed = maximum_speed
        self.current_speed = 0
        self.kilometer_counter = 0

    def accelerate(self, change):
        new_speed = self.current_speed + change

        if new_speed >= 0 and new_speed <= self.maximum_speed:
            self.current_speed = new_speed
        elif new_speed > self.maximum_speed:
            self.current_speed = self.maximum_speed
        else:
            self.current_speed = 0

    def drive(self, hours):
        self.kilometer_counter += self.current_speed * hours


class ElectricCar(Car):
    def __init__(self, registration_number, maximum_speed, battery_capacity):
        super().__init__(registration_number, maximum_speed)
        self.battery_capacity = battery_capacity


class GasolineCar(Car):
    def __init__(self, registration_number, maximum_speed, tank_volume):
        super().__init__(registration_number, maximum_speed)
        self.tank_volume = tank_volume


# Main program
electric_car = ElectricCar("ABC-15", 180, 52.5)
gasoline_car = GasolineCar("ACD-123", 165, 32.3)

electric_car.accelerate(120)
gasoline_car.accelerate(100)

electric_car.drive(3)
gasoline_car.drive(3)

print("Electric car:", electric_car.kilometer_counter, "km")
print("Gasoline car:", gasoline_car.kilometer_counter, "km")
