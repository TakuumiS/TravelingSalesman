from datetime import datetime

class Truck:

    def __init__(self, truck_id: int, packages: list[int], start_time: datetime):
        self.truck_id = truck_id
        self.speed = 18
        self.capacity = 16
        self.mileage = 0.0
        self.time = start_time
        self.departure_time = start_time
        self.packages_assigned = packages[:]
        self.packages_remaining = packages[:]
        self.location = "4001 South 700 East"
        self.route = []

        self.mileage_timestamps = []


    def __str__(self):
        return f"Truck {self.truck_id}: {self.packages_assigned}"


    def display_mileage(self, report_datetime: datetime) -> float:
        mileage = 0.0
        for miles, timestamp in self.mileage_timestamps:
            if timestamp <= report_datetime:
                mileage = miles

        return mileage
