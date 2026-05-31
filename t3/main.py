import heapq


def min_connection_cost(cables):
    if len(cables) <= 1:
        return 0

    heapq.heapify(cables)

    total_cost = 0

    while len(cables) > 1:
        first = heapq.heappop(cables)
        second = heapq.heappop(cables)

        current_cost = first + second
        total_cost += current_cost

        heapq.heappush(cables, current_cost)

    return total_cost


if __name__ == "__main__":
    cables = [4, 3, 2, 6]

    result = min_connection_cost(cables)

    print(f"Мінімальні загальні витрати: {result}")