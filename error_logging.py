"""Demonstrate exception handling and safe logging with fictional requests."""

import logging
from pathlib import Path
from tempfile import TemporaryDirectory


def validate_request(request_id: str, approved_roles: list[str]) -> None:
    if not request_id.strip():
        raise ValueError("Missing request identifier")
    if not approved_roles:
        raise ValueError("No approved roles")


def main() -> None:
    with TemporaryDirectory() as folder:
        log_path = Path(folder) / "demo-errors.log"
        logger = logging.getLogger("access_demo")
        logger.setLevel(logging.ERROR)
        logger.propagate = False
        handler = logging.FileHandler(log_path, encoding="utf-8")
        handler.setFormatter(logging.Formatter("%(levelname)s:%(name)s:%(message)s"))
        logger.addHandler(handler)

        try:
            try:
                validate_request("", ["Email"])
            except ValueError:
                logger.error("Request validation failed: missing identifier")

            try:
                validate_request("DEMO-002", [])
            except ValueError:
                logger.error("Request validation failed: empty approved role list")

            try:
                (Path(folder) / "missing-input.csv").read_text(encoding="utf-8")
            except FileNotFoundError:
                logger.error("Input file not found")

            try:
                roles = ["Email"]
                _ = roles[1]
            except IndexError:
                logger.error("Requested role index outside list bounds")
        finally:
            logger.removeHandler(handler)
            handler.close()

        print("Demonstration error log:")
        print(log_path.read_text(encoding="utf-8"))


if __name__ == "__main__":
    main()
