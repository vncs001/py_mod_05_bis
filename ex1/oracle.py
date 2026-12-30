import os
from dotenv import load_dotenv


DEFAULTS: dict[str, str] = {
    "MATRIX_MODE": "development",
    "DATABASE_URL": "sqlite:///local.db",
    "API_KEY": "",
    "LOG_LEVEL": "DEBUG",
    "ZION_ENDPOINT": "",
}


ENV_PATH: str = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                             ".env")


def load_config() -> dict[str, str]:
    load_dotenv(ENV_PATH)
    config: dict[str, str] = {}
    for name, default in DEFAULTS.items():
        config[name] = os.getenv(name) or default
    if config["MATRIX_MODE"] not in ("development", "production"):
        print(f"WARNING: Unknown MATRIX_MODE '{config['MATRIX_MODE']}', "
              "using development.\n")
        config["MATRIX_MODE"] = "development"
    return config


def show_missing() -> None:
    missing = [name for name in DEFAULTS if not os.getenv(name)]
    if not missing:
        return
    print("WARNING: Missing configuration, using default values:")
    for name in missing:
        print(f"  - {name}")
    print("Copy ex1/.env.example to ex1/.env and edit it.\n")


def show_config(config: dict[str, str]) -> None:
    if config["MATRIX_MODE"] == "production":
        database = "Connected to production instance"
        no_key = "BLOCKED - API_KEY is required in production"
    else:
        database = "Connected to local instance"
        no_key = "Not configured (optional in development)"
    api_access = "Authenticated" if config["API_KEY"] else no_key
    network = "Online" if config["ZION_ENDPOINT"] else "Offline"
    print("Configuration loaded:")
    print(f"Mode: {config['MATRIX_MODE']}")
    print(f"Database: {database}")
    print(f"API Access: {api_access}")
    print(f"Log Level: {config['LOG_LEVEL']}")
    print(f"Remote Network: {network}")


def is_env_ignored() -> bool:
    path = os.path.join(os.path.dirname(ENV_PATH), ".gitignore")
    try:
        with open(path, encoding="utf-8") as file:
            return ".env" in file.read().splitlines()
    except OSError:
        return False


def show_security() -> None:
    print("\nConfiguration security check:")
    if DEFAULTS["API_KEY"]:
        print("[KO] Hardcoded API_KEY found in DEFAULTS")
    else:
        print("[OK] No hardcoded secrets detected")
    if is_env_ignored():
        print("[OK] .env file properly ignored by git")
    else:
        print("[KO] .env is not listed in ex1/.gitignore")
    print("[OK] Production overrides available")


def main() -> None:
    print("\nORACLE STATUS: Consulting the configuration...\n")
    config = load_config()
    show_missing()
    show_config(config)
    show_security()
    print("\nThe Oracle sees all configurations.")


if __name__ == "__main__":
    main()
