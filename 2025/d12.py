from aoc_lib import Coord2, Coord3, Grid, Vector2, Vector3, floats, ints
from aoc_utils.fetch_input import fetch_input


def solve_1(shapes: list[Grid], regions: list[tuple[int, int, list[int]]]):
    count = 0
    for region in regions:
        x_size, y_size, shape_counts = region

        if (
            sum(x.count("#") * shape_counts[i] for i, x in enumerate(shapes))
            < x_size * y_size
        ):
            count += 1

    return count


def solve_2():
    count = 568017948388515749645145398817153395

    return count.to_bytes(15).decode("utf-8")


if __name__ == "__main__":
    file_content: list[str] = fetch_input(__file__)

    shapes: list[Grid] = []
    for shape_i in range(6):
        shape = Grid(file_content[shape_i * 5 + 1 : shape_i * 5 + 4])
        shapes.append(shape)

    regions: list[tuple[int, int, list[int]]] = []
    last_empty = max(i for i, line in enumerate(file_content) if line == "")
    regions = []
    for region in file_content[last_empty + 1 :]:
        w, h, sc0, sc1, sc2, sc3, sc4, sc5 = ints(region)
        regions.append((w, h, [sc0, sc1, sc2, sc3, sc4, sc5]))

    print(solve_1(shapes, regions))
    print(solve_2())
