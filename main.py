#Takumi Sakai
#Student ID: 012362473
#C950

"""
Project is composed of several parts:
1. csv_reader.py:
    Reads in the package and distance csv files. The package csv reader returns a hash table of packages.
    The distance csv reader returns a dictionary of distances in the format [(address1, address2), distance]
2. hash_table.py:
    Hash Table class implementation using lists. Used to store and retrieve the package data.
3. packages.py:
    Packages class implementation with details about each package.
4. truck.py:
    Truck class implementation with details about each truck.
5. deliver_packages.py:
    Contains the function start_delivery() that determines the route for each truck using the nearest neighbor algorithm.
6. main.py:
    Initializes the trucks, loads the packages, delivers the packages, and provides a user interface for queries.
"""
import datetime
import logging
from datetime import time, date, datetime

from csv_reader import read_packages, read_distance_table
from deliver_packages import start_delivery
from packages import Packages
from truck import Truck


def load_assets():
    # Set file paths for csv inputs
    package_file = "./Data/WGUPS Package File.csv"
    distance_file = "./Data/WGUPS Distance Table.csv"
    trucks = []

    # Read in data files
    packages_table = read_packages(package_file)
    distances = read_distance_table(distance_file)

    # Initialize trucks. Manually load packages.
    current_date = date.today()

    # Packages 13, 14, 15, 16, 19, 20 must be delivered together.
    truck1 = Truck(1, [1, 4, 5, 13, 14, 15, 16, 19, 20, 27, 29, 30, 31, 34, 37, 40], datetime.combine(current_date, time(8,00,00)))

    # Packages 3, 18, 36, 38 must be on Truck 2. 6, 25, 28, and 32 are delayed on a flight.
    truck2 = Truck(2, [2, 3, 6, 7, 10, 17, 18, 21, 22, 24, 25, 28, 32, 36, 38], datetime.combine(current_date, time(9,10,00)))

    #Start delivery of packages.
    start_delivery(truck1, packages_table, distances)
    start_delivery(truck2, packages_table, distances)

    #Truck 3 cannot deliver packages until Truck 1 returns.
    truck1_return_time = truck1.time

    #If Truck 1 returns before 10:20am, wait until then. Else leave once truck 1 returns.
    if truck1_return_time < datetime.combine(current_date, time(10,20,00)):
        truck3 = Truck(3, [8, 9, 11, 12, 23, 26, 33, 35, 39], datetime.combine(current_date, time(10,20,00)))
    else:
        truck3 = Truck(3, [8, 9, 11, 12, 23, 26, 33, 35, 39], truck1_return_time)

    #Package ID 9 has an incorrect address.
    package9 = Packages(9,
                        "410 S State St",
                        "Salt Lake City",
                        "UT",
                        "84111",
                        datetime.combine(current_date, time(17,0, 0)),
                        2.0)
    packages_table.add(package9.package_id, package9)

    start_delivery(truck3, packages_table, distances)

    logger.debug(f"Total miles travelled by all trucks: {truck1.mileage + truck2.mileage + truck3.mileage}")

    trucks.append(truck1)
    trucks.append(truck2)
    trucks.append(truck3)

    total_miles = 0
    for t in trucks:
        total_miles += t.mileage

    return packages_table, distances, trucks, total_miles, current_date


def main():
    print("======================")
    print(f"Welcome to WGUPS!")
    print("======================")

    while True:
        packages_table, distances, trucks, total_miles, current_date = load_assets()

        print(f"\nToday we have {packages_table.size} packages to deliver. "
              f"Based on our route estimates, the trucks are expected to travel a total of {total_miles:.2f} miles.\n")
        print(f"To see the status of all trucks and packages enter 1. \n"
              f"To exit the program enter 2.")

        user_input = input("Enter your choice: ")

        if user_input == "1":
            time_input = input("Please provide a time for the report in the format [HOUR:MINUTE AM/PM]: ")
            format_time = datetime.strptime(time_input, '%I:%M %p')
            report_datetime = datetime.combine(current_date, format_time.time())
            logger.debug(f"Report requested at {report_datetime}")
            for t in trucks:
                miles = t.display_mileage(report_datetime)
                print(f"\nTruck {t.truck_id} has driven {miles:.2f} miles as of {report_datetime.strftime('%I:%M %p')} and has been assigned the following packages:\n")
                # Header with extra buffer
                print(f"{'ID':<4} {'Street Address':<40} {'City/State/Zip':<30} {'Weight':<8} {'Deadline':<12} {'Delivery Time':<25} {'Status':<20}")
                print("-" * 150)
                for p in t.packages_assigned:
                    # Packages 6, 25, 28, and 32 are delayed on flight and will not arrive at hub until 9:05am.
                   if p in [6, 25, 28, 32] and report_datetime < datetime.combine(current_date, time(9,5,00)):
                       packages_table.get(p).display_status("Delayed")
                    # Package 9 has the incorrect address. Address will not be updated until 10:20 AM
                   elif p == 9 and report_datetime < datetime.combine(current_date, time(10,20,0)):
                       packages_table.get(p).display_status("Exception")
                   elif report_datetime < t.departure_time:
                       packages_table.get(p).display_status("Hub")
                   elif report_datetime < packages_table.get(p).delivered_time:
                       packages_table.get(p).display_status("Transit")
                   else:
                       packages_table.get(p).display_status("Delivered")
        elif user_input == "2":
            print("Thanks for using WGUPS! Exiting the program...")
            break
        else:
            print("Invalid input. Please try again.")



if __name__ == "__main__":
    #Configure logging.
    logging.basicConfig(
        #Change the level to DEBUG to see detailed logs.
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler("logs.log", mode="w"),
            logging.StreamHandler()
        ]
    )
    logger = logging.getLogger(__name__)
    logger.debug("WGUPS Simulation Started")

    main()