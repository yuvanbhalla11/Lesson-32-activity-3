class BMW:
    def fuel_type(self):
        print("BMW uses Petrol or Diesel.")

    def max_speed(self):
        print("BMW max speed is around 250 km/h.")


class Ferrari:
    def fuel_type(self):
        print("Ferrari uses high-performance Petrol.")

    def max_speed(self):
        print("Ferrari max speed is around 340 km/h.")


# Polymorphism in action
for car in (BMW(), Ferrari()):
    car.fuel_type()
    car.max_speed()
    print()  # for spacing