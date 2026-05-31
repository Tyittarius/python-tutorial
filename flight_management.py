def add_flight(flight_number,origin,destination,distance):

    flight={
        "flight_number":flight_number,
        "origin":origin,
        "destination":destination,
        "distance":distance
    }
    return flight

def display_flights(flights):

    if not flights:
        print("No flights in the list.")
    else:
        for flight in flights:
            print(
                f"Flight #{flight['flight_number']}: From {flight['origin']} to {flight['destination']}"
            )

def calculate_total_distance(flights):

    total_distance=sum(flight['distance'] for flight in flights)
    return total_distance         