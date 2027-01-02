import asyncio
import logging

from .bot import TeamBot
from .config import Settings


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
    logging.getLogger("httpx").setLevel(logging.WARNING)
    asyncio.run(TeamBot(Settings.from_env()).run())


if __name__ == "__main__":
    main()
