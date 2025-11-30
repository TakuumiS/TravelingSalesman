from datetime import datetime

class Packages:

    # ID, address, city, state, zip, deadline, weight
    def __init__(self, package_id: int, address: str, city: str, state: str, zipcode: str, deadline: datetime, weight: float):
        self.package_id = package_id
        self.address = address
        self.city = city
        self.state = state
        self.zipcode = zipcode
        self.deadline = deadline
        self.weight = weight
        self.status = "at the hub"
        self.delivered_time = None

    # Allows for easy printing of the package's information.
    def __str__(self):
        # Format delivered_time
        return (f"\t\tAddress:  {self.address}, {self.city}, {self.state} {self.zipcode}\n"
                f"\t\tDeadline: {self.deadline.strftime('%I:%M %p')}\n"
                f"\t\tWeight:   {self.weight} lbs\n"
                f"\t\tDelivery Time: {self.delivered_time}\n"
                f"\t\tStatus: {self.status}\n")

    def display_status(self, input: str):
       #For Package 9
        if input == "Exception":
            self.address = "300 State St"
            self.city = "Salt Lake City"
            self.state = "UT"
            self.zipcode = "84103"
            delivered_str = "Not delivered yet."
            self.status = "At the hub."
        elif input == "Delayed":
            self.status = "Delayed."
            delivered_str = "Not delivered yet."
        elif input == "Hub":
            self.status = "At the hub."
            delivered_str = "Not delivered yet."
        elif input == "Transit":
            self.status = "En route."
            delivered_str = "Not delivered yet."
        else:
            delivered_str = self.delivered_time.strftime('%I:%M %p')


        city_state = f"{self.city}, {self.state} {self.zipcode}"
        # Package row with same buffer
        print(f"{self.package_id:<4} "
              f"{self.address:<40} "
              f"{city_state:<30} "
              f"{self.weight:<8} "
              f"{self.deadline.strftime('%I:%M %p'):<12} "
              f"{delivered_str:<25} "
              f"{self.status:<20}")



