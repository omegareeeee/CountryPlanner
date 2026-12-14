
from graph import countryGraph
#Hard coded borders, since country borders don't change all that much
BORDERS = ( ("USA", "CAN"),
                    ("USA", "MEX"),
                    ("MEX", "BLZ"),
                    ("MEX", "GTM"),
                    ("GTM", "BLZ"),
                    ("GTM", "SLV"),
                    ("GTM", "HND"),
                    ("HND", "NIC"),
                    ("NIC", "CRI"),
                    ("CRI", "PAN"))

def get_country(country):
        input_country = input()

        if input_country == "quit":
            return -1
        if not country.contains_country(input_country):
            print("Not a valid country, Try Again (see reference doc for input format)")
            return None
        
        return input_country

def main():
    country = countryGraph()
    country.build_graph_from_border(BORDERS)

    while True:

        while True:
            print("Starting Country: ")
            res = get_country(country)

            if res == -1:
                print("Shutting Down")
                return 0

            if res:
                start_country = res
                break


        while True:
            print("Destination Country: ")
            res = get_country(country)

            if res == -1:
                print("Shutting Down")
                return 0

            if res:
                dest_country = res
                break


        route = country.bfs(start_country, dest_country)
        if route == None:
            print(f"The Path from {start_country} to {dest_country} does not exist (from the ground)")

        print("Route: ", route)


if __name__ == "__main__":
    main()