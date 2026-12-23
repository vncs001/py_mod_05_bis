import os
import site
import sys


def is_venv() -> bool:
    return sys.prefix != sys.base_prefix


def show_inside() -> None:
    print("LABORATORY STATUS: The laboratory is sealed")


def show_outside() -> None:
    print("LABORATORY STATUS: You are working in the open")


if __name__ == "__main__":
    if is_venv():
        show_inside()
    else:
        show_outside()
