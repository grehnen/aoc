from heapq import heapify, heappop


class Range:
    """
    Inclusive range
    """

    def __init__(self, *args: int | tuple[int, int]):
        if len(args) == 1 and isinstance(args[0], tuple) and len(args[0]) == 2:
            low, high = args[0]
        elif len(args) == 2:
            low, high = args
        else:
            raise TypeError("Range() takes either a tuple or two integer arguments")

        if not (isinstance(low, int) and isinstance(high, int)):
            raise TypeError("Range() takes either a tuple or two integer arguments")

        assert low <= high, f"low ({low}) > high ({high})"
        self.low: int = low
        self.high: int = high

    def __add__(self, other: int):
        return Range(self.low + other, self.high + other)

    def __sub__(self, other: int):
        return Range(self.low - other, self.high - other)

    def __rsub__(self, other: int):
        return Range(other - self.high, other - self.low)

    def __contains__(self, item: int):
        return self.low <= item and self.high >= item

    def __repr__(self) -> str:
        return f"Range({self.low},{self.high})"

    def __len__(self):
        return self.high - self.low + 1

    def __iter__(self):
        yield from range(self.low, self.high + 1)

    def __eq__(self, other: "Range") -> bool:
        return self.low == other.low and self.high == other.high

    def __lt__(self, other: "Range") -> bool:
        return self.low < other.low

    def is_valid(self):
        return self.low <= self.high

    def is_connected(self, other: "Range") -> bool:
        return not (self.high < other.low - 1 or other.high < self.low - 1)

    def split(self, at: int, inclusive=True):
        assert at in self
        return (Range(self.low, at), Range(at, self.high))

    @staticmethod
    def create_ranges_from_set(int_set: set[int]) -> set["Range"]:
        ranges: set[Range] = set()
        while int_set:
            i = int_set.pop()
            j = i
            while i + 1 in int_set:
                i += 1
                int_set.remove(i)
            while j - 1 in int_set:
                j -= 1
                int_set.remove(j)
            ranges.add(Range(j, i))

        return ranges

    def merge_range(self, other: "Range") -> "Range":
        assert self.is_connected(other)

        self.low = min(self.low, other.low)
        self.high = max(self.high, other.high)
        return self

    @staticmethod
    def merge_range_list(range_list: list["Range"]) -> list["Range"]:
        new_ranges: list[Range] = []
        heapify(range_list)
        r = heappop(range_list)
        while range_list:
            nr = heappop(range_list)
            if nr.is_connected(r):
                r.merge_range(nr)
            else:
                new_ranges.append(r)
                r = nr
        new_ranges.append(r)

        return new_ranges
