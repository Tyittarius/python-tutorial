from flight_management import add_flight, calculate_total_distance, display_flights

flight_list=[]

flight1=add_flight("AA123","JFK","LAX",2500.5)
flight2=add_flight("UA456","ORD","SFO",1800.25)
flight3=add_flight("DL789","ATL","MTA",1200.75)

print(flight1)
print(flight2)
print(flight3)

flight_list.extend([flight1,flight2,flight3])
#display all flights
print('Available flights: ')
display_flights(flight_list)

# claculate and display the total distance
total_distance= calculate_total_distance(flight_list)
print(f"\nTotal Distance Traveled: {total_distance} miles")

