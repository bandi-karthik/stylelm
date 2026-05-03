import sys
from typing import Dict, Optional

from func import solve
from triangle import Triangle


TRIANGLE_ARGUMENTS = ("-a", "-b", "-c", "-alpha", "-beta", "-gamma")


def parse_triangle_arguments(arguments: list[str]) -> Dict[str, Optional[float]]:
    parsed_values = {name.lstrip("-"): None for name in TRIANGLE_ARGUMENTS}

    for option in TRIANGLE_ARGUMENTS:
        if option in arguments:
            value_index = arguments.index(option) + 1
            parsed_values[option.lstrip("-")] = float(arguments[value_index])

    return parsed_values


def build_triangle(values: Dict[str, Optional[float]]) -> Triangle:
    triangle = Triangle()
    triangle.a = values["a"]
    triangle.b = values["b"]
    triangle.c = values["c"]
    triangle.alpha = values["alpha"]
    triangle.beta = values["beta"]
    triangle.gamma = values["gamma"]
    return triangle


if __name__ == "__main__":
    triangle_values = parse_triangle_arguments(sys.argv[1:])
    triangle = build_triangle(triangle_values)
    solve(triangle)
    print(triangle)
