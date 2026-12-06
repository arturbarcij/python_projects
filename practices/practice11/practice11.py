from abc import ABC, abstractmethod

class Vehicle(ABC): # parent class Vehicle with parameters # n of Wheels, type of vehicle, weight, max velocity, n of passengers, cost

    def __init__(self, weight, cost): # vehicle constructor
        self._weight = weight
        self._cost = cost

    @abstractmethod
    def set_driving(self, status: bool) -> None:
        """Record wheter this vehicle is driving."""

    def is_driving(self) -> bool:
        return self._driving


class Car(Vehicle):
    def set_driving(self, status: bool) -> None:
        self._driving = status

car = Car(80, 5)
car.set_driving(True)
assert car.is_driving() is True

print(car._weight)
print(car._cost)
print(car)

### Test cases
print("Test1")

print("Test2")

print("Test3")