class Car:
    def __init__(self, fuel_type, max_speed):
        self.fuel_type = fuel_type
        self.max_speed = max_speed

    def fuel_type(self):
        return self.fuel_type

    def max_speed(self):
        return self.max_speed
class BMW(Car):
    def __init__(self, fuel_type, max_speed):
        super().__init__(fuel_type, max_speed)

    def display_details(self):
        print(f"BMW - Fuel Type: {self.fuel_type}, Max Speed: {self.max_speed} km/h")
class Ferrari(Car):
    def __init__(self, fuel_type, max_speed):
        super().__init__(fuel_type, max_speed)

    def display_details(self):
        print(f"Ferrari - Fuel Type: {self.fuel_type}, Max Speed: {self.max_speed} km/h")
def show_car_info(car):
    car.display_details()
if __name__ == "__main__":
    bmw = BMW("Petrol", 240)
    ferrari = Ferrari("Petrol", 320)
    show_car_info(bmw)
    show_car_info(ferrari)