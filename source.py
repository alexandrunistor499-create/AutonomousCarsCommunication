import math

class Car:
    def __init__(self, manufacturer, model, vin):
        self.manufacturer = manufacturer
        self.model = model
        self.vin = vin

class OtherCar(Car):
    def __init__(self, manufacturer, model, vin, x, y):
        Car.__init__(self, manufacturer, model, vin)

        self.location = (x, y)
        self.distance = 0

class MyCar(Car):
    def __init__(self, manufacturer, model, vin):
        Car.__init__(self, manufacturer, model, vin)

        self.speed = 0
        self.location = (0.0, 0.0)
        self.odometer = 0

        self.received_info = {}
        self.events_info = []

    def calculate_distance(self, other_location:tuple) -> float:
        x1, y1 = self.location
        x2, y2 = other_location
        return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)

    def receive_info(self,manufacturer, model, vin, x, y):
        other_car = OtherCar(manufacturer, model, vin, x, y)
        other_car.distance = self.calculate_distance( other_car.location)
        self.received_info[vin] = other_car

    def send_info(self, car:"MyCar"):
        x, y = self.location
        car.receive_info(self.manufacturer, self.model, self.vin, x, y )

    def set_speed(self, speed):
        self.speed = speed

    def set_location(self, location):
        self.location = location

    def set_odometer(self, odometer):
        self.odometer = odometer

    def set_event(self, event):
        clean_list = []

        new_event = {
            "event": event,
            "odometer": self.odometer
        }
        self.events_info.append(new_event)

        limit = self.odometer - 100

        for event in self.events_info:
            if event["odometer"] > limit:
                clean_list.append(event)

        self.events_info = clean_list

    def get_closest_car(self):
        cars_list = list(self.received_info.values())
        closest_car = cars_list[0]
        min_dist = closest_car.distance

        for vin,info in self.received_info.items():
            if info.distance < min_dist:
                min_dist = info.distance
                closest_car = info

        print("Closest car is", closest_car.vin)

        return closest_car