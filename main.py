
from algorithms.sorting import read_parcels, merge_sort
from algorithms.knapsack import knapsack
from algorithms.dijkstra import read_graph, dijkstra, get_path
from algorithms.tsp import nearest_neighbor

def main():
    capacity = 15
    warehouse = "L1"

    parcels = read_parcels()
    sorted_parcels = merge_sort(parcels)

    graph, locations = read_graph()

    print("\n========== MINI COURIER PLANNER ==========")

    print("\n========== 1. PARCEL PRIORITIZATION ==========")

    for parcel in sorted_parcels:
        print("\nParcel ID:", parcel["parcel_id"])
        print("Customer:", parcel["customer_name"])
        print("Weight:", parcel["weight"], "kg")
        print("Value:", parcel["value"])
        print("Priority:", parcel["priority"])
        print("Deadline:", parcel["deadline"])
        print("Destination:", locations.get(parcel["destination"], parcel["destination"]))

    print("\n========== 2. OPTIMIZED PACKAGE SELECTION ==========")

    selected, maximum_value = knapsack(sorted_parcels, capacity)

    total_weight = 0

    for parcel in selected:
        print("\nParcel ID:", parcel["parcel_id"])
        print("Customer:", parcel["customer_name"])
        print("Weight:", parcel["weight"], "kg")
        print("Value:", parcel["value"])
        print("Destination:", locations.get(parcel["destination"], parcel["destination"]))

        total_weight += int(parcel["weight"])

    print("\nTotal Weight:", total_weight, "kg")
    print("Vehicle Capacity:", capacity, "kg")
    print("Maximum Total Value:", maximum_value)

    print("\n========== 3. SHORTEST DELIVERY PATHS ==========")

    destinations = set(parcel["destination"] for parcel in selected)

    for destination in sorted(destinations):
        distances, previous = dijkstra(graph, warehouse)

        path = get_path(previous, destination)

        path_names = [locations.get(node, node) for node in path]

        print("\nDestination:", locations.get(destination, destination))
        print("Shortest Path:", " -> ".join(path_names))
        print("Distance:", distances[destination], "km")

    print("\n========== 4. FINAL DELIVERY ROUTE ==========")

    route, total_distance = nearest_neighbor(
        graph, warehouse, destinations
    )

    route_names = [locations.get(node, node) for node in route]

    print("Delivery Route:", " -> ".join(route_names))
    print("Total Route Distance:", total_distance, "km")


    print("\n========== 5. FINAL SUMMARY ==========")

    print("Total Parcels Received:", len(parcels))
    print("Total Parcels Selected:", len(selected))
    print("Total Parcels Not Selected:", len(parcels) - len(selected))

    print("Total Vehicle Capacity:", capacity, "kg")
    print("Total Weight Loaded:", total_weight, "kg")
    print("Remaining Capacity:", capacity - total_weight, "kg")

    print("Total Package Value:", maximum_value)
    print("Total Delivery Destinations:", len(destinations))
    print("Total Route Distance:", total_distance, "km")

    print("\nSelected Parcel IDs:")
    for parcel in selected:
        print(parcel["parcel_id"], "-", parcel["customer_name"])

    print("\n========== COURIER PLANNING COMPLETED ==========")


    print("\n========== PLANNING COMPLETED ==========")
     

if __name__ == "__main__":
    main()
