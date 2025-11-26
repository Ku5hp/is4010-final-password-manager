"""Entry point for the password manager CLI."""
from .cli import main


def run() -> None:
    main()


if __name__ == "__main__":
    run()
