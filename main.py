
from graph import countryGraph
#Hard coded borders, since country borders don't change all that much
BORDERS = (
    ("USA", "CAN"),
    ("USA", "MEX"),
    ("MEX", "BLZ"),
    ("MEX", "GTM"),
    ("GTM", "BLZ"),
    ("GTM", "SLV"),
    ("GTM", "HND"),
    ("SLV", "HND"),
    ("HND", "NIC"),
    ("NIC", "CRI"),
    ("CRI", "PAN"),
    ("PAN", "COL"),
    ("COL", "VEN"),
    ("COL", "ECU"),
    ("COL", "PER"),
    ("COL", "BRA"),
    ("VEN", "BRA"),
    ("VEN", "GUY"),
    ("GUY", "BRA"),
    ("GUY", "SUR"),
    ("SUR", "BRA"),
    ("SUR", "GUF"),
    ("GUF", "BRA"),
    ("ECU", "PER"),
    ("PER", "BRA"),
    ("PER", "BOL"),
    ("PER", "CHL"),
    ("BOL", "BRA"),
    ("BOL", "CHL"),
    ("BOL", "PRY"),
    ("BOL", "ARG"),
    ("PRY", "BRA"),
    ("PRY", "ARG"),
    ("ARG", "CHL"),
    ("ARG", "BRA"),
    ("ARG", "URY"),
    ("URY", "BRA"),
)

def get_country(country):
    while True:
        input_country = input()

        #cleans input, to allow user to input data case insensitive
        input_country = input_country.upper()
        input_country = input_country.strip()

        if input_country == "QUIT":
            return -1

        #should restart the loop, since we want to re-prompt
        if not country.contains_country(input_country):
            print("Not a valid country, Try Again (see reference doc for input format)")
            continue

        break

    return input_country

def main():
    country = countryGraph()
    country.build_graph_from_border(BORDERS)

    while True:
        #gets the input for the country to start at
        print("Starting Country: ", end="")
        start_country = get_country(country)
        if start_country == -1:
            print("Shutting Down")
            return 0

        #gets the input for the country to end at
        print("Destination Country: ", end="")
        dest_country = get_country(country)
        if dest_country == -1:
            print("Shutting Down")
            return 0
        
        route = country.bfs(start_country, dest_country)
        if route == None:
            print(f"The Path from {start_country} to {dest_country} does not exist (from the ground)")

        print("Route: ", route)


if __name__ == "__main__":
    main()