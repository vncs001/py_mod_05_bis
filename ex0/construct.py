import os
import site
import sys


def is_venv() -> bool:
    return sys.prefix != sys.base_prefix


def show_outside() -> None:
    print("\nLABORATORY STATUS: You are working in the open\n")
    print(f"Current Python: {sys.executable}\n"
          "Virtual Environment: None detected\n")
    print("WARNING: You are in the global environment!\n"
          "Every reagent you install here leaks into the whole system.\n")
    print("To seal the laboratory, run:\n"
          "python3 -m venv lab_env\n"
          "source lab_env/bin/activate # On Unix\n"
          "lab_env\\Scripts\\activate # On Windows\n\n"
          "Then run this program again.")
    print("\nGlobal package location:\n"
          f"{site.getsitepackages()[0]}")


def show_inside() -> None:
    print("\nLABORATORY STATUS: The laboratory is sealed\n")
    print(f"Current Python: {sys.executable}\n"
          f"Virtual Environment: {os.path.basename(sys.prefix)}\n"
          f"Environment Path: {sys.prefix}\n")
    print("SUCCESS: You are working in an isolated environment!\n"
          "Safe to install reagents without affecting\n"
          "the global system.\n")
    print("Reagent installation path:\n"
          f"{site.getsitepackages()[0]}")
    print("\nGlobal package locations (not used here):")
    for path in site.getsitepackages([sys.base_prefix]):
        if os.path.isdir(path):
            print(path)


if __name__ == "__main__":
    if is_venv():
        show_inside()
    else:
        show_outside()
