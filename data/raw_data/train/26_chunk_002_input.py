def generate_parentheses(current, open_count, close_count, pair_count, results):
    if len(current) == 2 * pair_count:
        results.append(current)
        return

    if open_count < pair_count:
        generate_parentheses(current + '(', open_count + 1, close_count, pair_count, results)
    if close_count < open_count:
        generate_parentheses(current + ')', open_count, close_count + 1, pair_count, results)


def daily_temperatures(temperatures):
    waits = [0] * len(temperatures)
    stack = []
    for index, temperature in enumerate(temperatures):
        while stack and temperature > temperatures[stack[-1]]:
            previous_index = stack.pop()
            waits[previous_index] = index - previous_index
        stack.append(index)
    return waits


def count_car_fleets(target, positions, speeds):
    position_speed_map = dict(sorted(zip(positions, speeds), reverse=True))
    fleets = []
    for position, speed in position_speed_map.items():
        arrival_time = (target - position) // speed
        if not fleets or fleets[-1] < arrival_time:
            fleets.append(arrival_time)
    return len(fleets)


parentheses_results = []
generate_parentheses('', 0, 0, 3, parentheses_results)
print(parentheses_results)
print(daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]))
print(count_car_fleets(12, [10, 8, 0, 5, 3], [2, 4, 1, 1, 3]))
