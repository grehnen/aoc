from typing import Any, Literal, overload

type Nested = list[Nested | str]


@overload
def parse_nested(input: list[str], depth: Literal[1]) -> list[list[str]]: ...
@overload
def parse_nested(input: list[str], depth: Literal[2]) -> list[list[list[str]]]: ...
@overload
def parse_nested(
    input: list[str], depth: Literal[3]
) -> list[list[list[list[str]]]]: ...
@overload
def parse_nested(
    input: list[str], depth: Literal[4]
) -> list[list[list[list[list[str]]]]]: ...
def parse_nested(input: list[str], depth: int) -> Any:
    max_nest_level = get_max_nest_level(input)
    assert depth == max_nest_level, (
        f"Expected nesting depth {depth}, input has {max_nest_level}"
    )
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


def set_nested_value(nested: Nested, index: list[int], value: str):
    for i in index:
        if len(nested) <= i:
            nested.append([])
        child = nested[i]
        assert isinstance(child, list)
        nested = child

    nested.append(value)


def update_index(index: list[int], blank_count: int):
    index[-blank_count] += 1
    for i in range(-blank_count + 1, 0):
        index[i] = 0
