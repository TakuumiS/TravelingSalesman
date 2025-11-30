import logging
from datetime import timedelta

from hash_table import HashTable
from truck import Truck

#Configure logging.
logger = logging.getLogger(__name__)

def start_delivery(truck: Truck, packages_table: HashTable, distances: dict):
    # Loop through all packages in the truck. Create a list of addresses to deliver to.
    addresses_to_deliver = []
    for p in truck.packages_assigned:
        if packages_table.get(p).address not in addresses_to_deliver:
            addresses_to_deliver.append(packages_table.get(p).address)
        packages_table.get(p).status = "En route."
        logger.debug(f"Package {p} is now en route on truck {truck.truck_id}. Time is {truck.time}")

    # Loop through all addresses and find the shortest distance to deliver to.
    while len(addresses_to_deliver) > 0:
        min_distance = 9999
        min_address = ""
        for address in addresses_to_deliver:
            if distances[(truck.location, address)] < min_distance:
                min_distance = distances[(truck.location, address)]
                min_address = address

        #set the next location to the address with the shortest distance
        truck.location = min_address

        #update the truck's time and mileage
        trip_duration = min_distance / truck.speed
        truck.time += timedelta(hours=trip_duration)
        truck.mileage += min_distance
        truck.mileage_timestamps.append([truck.mileage, truck.time])

        #update the status of each package to "delivered".
        for p in truck.packages_assigned:
            logger.debug(f"Package {p} destination is {packages_table.get(p).address}. Min address is {min_address}")
            if packages_table.get(p).address == min_address:
                packages_table.get(p).status = "Delivered."
                packages_table.get(p).delivered_time = truck.time

                logger.debug(f"Truck {truck.truck_id} has delivered package {p} to {min_address}. Time is {truck.time}. Delivery time is {packages_table.get(p).delivered_time}.")
                truck.packages_remaining.remove(p)

        #remove the address from the list of addresses to deliver to
        addresses_to_deliver.remove(min_address)

        # debug print
        logger.debug(f"{truck.time}: Truck {truck.truck_id} is at {truck.location}. Packages remaining: {truck.packages_remaining}")

    # return truck to hub
    return_trip = distances[(truck.location, "4001 South 700 East")]
    trip_duration = return_trip / truck.speed
    truck.time += timedelta(hours=trip_duration)
    truck.mileage += return_trip
    truck.location = "4001 South 700 East"
    truck.mileage_timestamps.append([truck.mileage, truck.time])


    logger.debug(f"Miles travelled: {truck.mileage}. Truck is back at {truck.location}. Time is {truck.time}.")





