from collections import deque


def calculate_distance(start_pos: str, instructions: str) -> int:
    waypoints = deque("roygbv")
    distance = 0
    current_pos = start_pos
    program = deque(instructions)
    while len(program) > 0:
        move = program.popleft()
        if current_pos == move:
            step = 6
        else:
            step = waypoints.index(move)
        current_pos=move
        waypoints.rotate(-step)
        distance += step

    return distance

if __name__ == "__main__":
    with open('../input.txt', "r") as data:
        text = data.readline().strip()
        #reverse waypoints after r so we pick the next letter that is furthest away.
        waypoints = deque("rvbgyo")
        new_program = [waypoint for waypoint in waypoints for char in text if char == waypoint]
        print(''.join(new_program))
        d = calculate_distance("r", ''.join(new_program))
        print(d)
