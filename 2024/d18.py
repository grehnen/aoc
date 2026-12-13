from aoc_lib import Coord2, Grid, Vector2, floats, ints
from aoc_utils.fetch_input import fetch_input

file_content: list[str] = fetch_input(__file__)

grid = Grid.dots(71, 71)

for i in range(1024):
    coord = Coord2(tuple(ints(file_content[i])))
    grid[coord] = "#"


def solve(grid):
    current_location = Coord2(0, 0)
    goal = Coord2(70, 70)
    directions = Vector2.all_directions(diagonal=False)
    locations: dict[Coord2, int] = {current_location: 0}
    prev_step: dict[Coord2, Coord2 | None] = {current_location: None}
    visited: set[Coord2] = set()

    while current_location != goal:
        for direction in directions:
            new_location = current_location + direction
            if (
                grid.is_in_bounds(new_location)
                and new_location not in visited
                and grid[new_location] != "#"
            ):
                locations[new_location] = locations[current_location] + 1
                prev_step[new_location] = current_location
        visited.add(current_location)
        del locations[current_location]
        if not locations:
            return None
        current_location = min(
            locations,
            key=lambda k: locations[k] + Vector2(goal - k).manhattan_distance(),
        )
    path: set[Coord2] = set()
    back_track = goal
    while back_track:
        path.add(back_track)
        back_track = prev_step[back_track]
    return path


path_a = solve(grid)
if path_a:
    print(len(path_a))

i = 1024
path_b = path_a or {}
while True:
    coord = Coord2(tuple(ints(file_content[i])))
    grid[coord] = "#"
    if coord in path_b:
        path_b = solve(grid)
        if not path_b:
            break
    i += 1


print(grid)
print(Coord2(tuple(ints(file_content[i]))))
