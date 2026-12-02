class Trip:
    def __init__(self, destination, distance, gasCost, mileage):
        self.destination = destination
        self.distance = float(distance)
        self.gasCost = float(gasCost)
        self.mileage = float(mileage)
        
    def display(self):
        print(self.destination, self.distance, self.gasCost, self.mileage)
        
trips = Trip("New York", 300, 3.5, 25)
trips.display()