
import heapq

# Traffic cost values
traffic_cost = {
    "LOW": 1,
    "MEDIUM": 1.5,
    "HIGH": 3
}

# Road network
graph = {
    'A': {'B': (4, 'HIGH'), 'C': (2, 'LOW')},
    'B': {'A': (4, 'HIGH'), 'C': (1, 'MEDIUM'),
          'D': (5, 'LOW')},
    'C': {'A': (2, 'LOW'), 'B': (1, 'MEDIUM'),
          'D': (8, 'HIGH')},
    'D': {'B': (5, 'LOW'), 'C': (8, 'HIGH'),
          'E': (2, 'LOW')},
    'E': {'D': (2, 'LOW')}
}


# Find shortest traffic-adjusted path
def shortest_path(graph, start, destination):

    distances = {node: float('inf') for node in graph}
    previous = {node: None for node in graph}

    distances[start] = 0
    queue = [(0, start)]

    while queue:

        current_cost, current_node = heapq.heappop(queue)

        if current_cost > distances[current_node]:
            continue

        if current_node == destination:
            break

        for neighbour, (distance, traffic) in graph[current_node].items():

            cost = distance * traffic_cost[traffic]
            new_cost = current_cost + cost

            if new_cost < distances[neighbour]:

                distances[neighbour] = new_cost
                previous[neighbour] = current_node

                heapq.heappush(queue, (new_cost, neighbour))

    if distances[destination] == float('inf'):
        return None, float('inf')

    path = []
    current = destination

    while current is not None:
        path.append(current)
        current = previous[current]

    path.reverse()

    return path, distances[destination]


# Multi-stop delivery optimization
def delivery_route(graph, start, delivery_stops):

    if start not in graph:
        raise ValueError("Invalid starting location")

    if not delivery_stops:
        raise ValueError("No delivery stops provided")

    if any(stop not in graph for stop in delivery_stops):
        raise ValueError("Invalid delivery location")

    if start in delivery_stops:
        raise ValueError("Starting location cannot be a delivery stop")

    if len(delivery_stops) != len(set(delivery_stops)):
        raise ValueError("Duplicate delivery locations found")

    remaining_stops = list(delivery_stops)

    current_location = start
    complete_route = [start]
    total_cost = 0

    delivery_order = []

    # Visit the nearest remaining delivery stop
    while remaining_stops:

        best_stop = None
        best_path = None
        best_cost = float('inf')

        for stop in remaining_stops:

            path, cost = shortest_path(
                graph, current_location, stop
            )

            if cost < best_cost:
                best_stop = stop
                best_path = path
                best_cost = cost

        if best_stop is None or best_path is None:
            print("No complete delivery route available!")
            return None

        # Add the selected path
        complete_route.extend(best_path[1:])
        total_cost += best_cost

        delivery_order.append(best_stop)

        print("Delivered package at:", best_stop)

        current_location = best_stop
        remaining_stops.remove(best_stop)

    result = {
        "vehicle_type": "Delivery Vehicle",
        "start": start,
        "delivery_order": delivery_order,
        "route": complete_route,
        "total_cost": total_cost,
        "algorithm": "Dijkstra + Nearest Next Stop",
        "status": "ALL DELIVERIES COMPLETED"
    }

    print("\n===== LOGISTICS MANAGEMENT =====")
    print("Vehicle Type: Delivery Vehicle")
    print("Starting Location:", start)
    print("Delivery Order:", " -> ".join(delivery_order))
    print("Optimized Delivery Route:", " -> ".join(complete_route))
    print("Traffic-Adjusted Total Cost:", total_cost)
    print("Total Delivery Stops:", len(delivery_order))
    print("Delivery Status:", result["status"])

    return result


# Execute multi-stop delivery
delivery_result = delivery_route(
    graph,
    'A',
    ['B', 'D', 'E']
)
