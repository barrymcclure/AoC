from collections import deque

waypoints = deque("roygbv")
distance = 0
current_pos = 'r'
with open('../input.txt', "r") as data:
    instructions = deque(data.readline().strip())
    while len(instructions) > 0:
        move = instructions.popleft()
        if current_pos == move:
            step = 6
        else:
            step = waypoints.index(move)
        current_pos=move
        waypoints.rotate(-step)
        distance += step

    print(f"The distance the robot traveled is {distance}")
