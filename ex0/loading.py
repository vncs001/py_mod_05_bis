import importlib


REAGENTS: dict[str, str] = {
    "pandas": "Data manipulation ready",
    "numpy": "Numerical computation ready",
}


def get_version(name: str) -> str | None:
    try:
        module = importlib.import_module(name)
    except ImportError:
        return None
    return str(module.__version__)


def check_reagents() -> list[str]:
    missing: list[str] = []
    print("Checking dependencies:\n")
    for name, description in REAGENTS.items():
        version = get_version(name)
        if version is None:
            print(f"[MISSING] {name} - Not installed")
            missing.append(name)
        else:
            print(f"[OK] {name} ({version}) - {description}")
    return missing


def show_install_help(missing: list[str]) -> None:
    print(f"\nMissing reagents: {', '.join(missing)}\n")
    print("Install with pip:\n"
          "pip install -r ex0/requirements.txt\n")
    print("Install with Poetry:\n"
          "cd ex0 && poetry install")


def show_comparison() -> None:
    print("\npip vs Poetry:\n"
          "  requirements.txt declares what to install; "
          "pip resolves it at install time.\n"
          "  pyproject.toml declares the same constraints, "
          "and Poetry pins the resolved\n"
          "  versions in poetry.lock so every install is identical.")


def main() -> None:
    print("\nREAGENT STATUS: Loading reagents...\n")
    missing = check_reagents()
    show_comparison()
    if missing:
        show_install_help(missing)
    else:
        print("\nAll reagents present and accounted for.")


if __name__ == "__main__":
    main()
