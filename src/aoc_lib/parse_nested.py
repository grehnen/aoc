type Nested = list[Nested] | list[str]


def parse_nested(input: list[str]) -> Nested:
    max_nest_level = get_max_nest_level(input)
    index = [0] * max_nest_level
    nested_input: Nested = []
    blank_count = 0
    for line in input:
        if not line:
            blank_count += 1
            continue
        elif blank_count:
            update_index(index, blank_count)
            blank_count = 0

        set_nested_value(nested_input, index, line)

    return nested_input


def get_max_nest_level(input: list[str]):
    max_empty_lines = 0
    current_empty_lines = 0
    for line in input:
        if not line:
            current_empty_lines += 1
            max_empty_lines = max(max_empty_lines, current_empty_lines)
        else:
            current_empty_lines = 0
    return max_empty_lines


def set_nested_value(nested: list, index: list[int], value):
    for i in index:
        if len(nested) <= i:
            nested.append([])
        nested = nested[i]

    nested.append(value)


def update_index(index: list[int], blank_count: int):
    index[-blank_count] += 1
    for i in range(-blank_count + 1, 0):
        index[i] = 0
