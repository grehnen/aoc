class Coord3:
    def __init__(self, *args: int | tuple[int, int, int]):
        if len(args) == 1 and isinstance(args[0], tuple) and len(args[0]) == 3:
            x, y, z = args[0]
        elif len(args) == 3:
            x, y, z = args
        else:
            raise TypeError("Coord3() takes either a tuple or three integer arguments")

        if not (isinstance(x, int) and isinstance(y, int) and isinstance(z, int)):
            raise TypeError("Coord3() takes either a tuple or three integer arguments")

        self.x: int = x
        self.y: int = y
        self.z: int = z

    def __sub__(self, other) -> "Coord3":
        if isinstance(other, Coord3):
            return Coord3(self.x - other.x, self.y - other.y, self.z - other.z)
        elif (
            isinstance(other, tuple)
            and len(other) == 3
            and all(isinstance(i, int) for i in other)
        ):
            return Coord3(self.x - other[0], self.y - other[1], self.z - other[2])
        else:
            raise TypeError("Operand must be Coord3 or tuple of three integers")

    def __iter__(self):
        return iter((self.x, self.y, self.z))

    def __repr__(self) -> str:
        return f"({self.x}, {self.y}, {self.z})"


class Vector3(Coord3):
    def __init__(self, *args: int | tuple[int, int, int] | Coord3) -> None:
        if len(args) == 1 and isinstance(args[0], Coord3):
            self.x, self.y, self.z = args[0]
        elif len(args) == 1 and isinstance(args[0], tuple):
            super().__init__(args[0])
        elif (
            len(args) == 3
            and isinstance(args[0], int)
            and isinstance(args[1], int)
            and isinstance(args[2], int)
        ):
            super().__init__(args[0], args[1], args[2])
        else:
            raise TypeError("Vector2() takes a Coord2, a tuple, or two integers")

    def euclidean_distance(self) -> float:
        return (self.x**2 + self.y**2 + self.z**2) ** 0.5
