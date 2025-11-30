import csv
from datetime import time, datetime
from typing import Dict

from hash_table import HashTable
from packages import Packages

# Initialize the HashTable
package_table = HashTable()

# Read the packages from the CSV file and add them to the HashTable.
def read_packages(filename: str) -> HashTable:
    with open(filename, newline='') as package_file:
        package_reader = csv.reader(package_file, delimiter=',')
        next(package_reader)
        for row in package_reader:
            package_id = int(row[0].strip())
            address = row[1].strip()
            city = row[2].strip()
            state = row[3].strip()
            zip_code = row[4].strip()
            if row[5].strip() == "EOD":
                deadline = time(17,0, 0)
            else:
                deadline = datetime.strptime(row[5].strip(), '%I:%M %p').time()
            weight = float(row[6].strip())
            packages = Packages(package_id, address, city, state, zip_code, deadline, weight)
            package_table.add(package_id, packages)
    return package_table

# Read the distance table from the CSV file and return a dictionary of distances.
def read_distance_table(filename: str):
    address = []
    distances: Dict[(str, str), float] = {}
    with (open(filename, newline='') as distance_file):
        distance_reader = list(csv.reader(distance_file))
        for header in distance_reader[0][1:]:
            address.append(header)
        for row in distance_reader[1:]:
            for i, val in enumerate(row[1:]):
                if val == '':
                    continue
                distances[(row[0], address[i])] = float(val)
                distances[(address[i], row[0])] = float(val)

    return distances