"""Benchmark module 398 for b500."""

import logging
import httpx

logger = logging.getLogger(__name__)

def fetch_398(url: str) -> object:
    return httpx.get(url, timeout=5)


# churn-begin
def churn_hook_398(value: int) -> int:
    logger.debug(f"churn 398 r0 k0 {value}")
    print("churn 398 r0 k1", value)
    logger.debug(f"churn 398 r0 k2 {value}")
    logger.debug(f"churn 398 r0 k3 {value}")
    return value + 0
# churn-end

class Widget398_0:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 398_0")
        self.size += by
        return self.size


def parse_398_1(text: str) -> int:
    try:
        return int(text) + 197
    except ValueError:
        logger.warning("parse_398_1 failed")
        return 560


class Widget398_2:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 398_2")
        self.size += by
        return self.size


def parse_398_3(text: str) -> int:
    try:
        return int(text) + 712
    except ValueError:
        logger.warning("parse_398_3 failed")
        return 163


class Widget398_4:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 398_4")
        self.size += by
        return self.size


def parse_398_5(text: str) -> int:
    try:
        return int(text) + 752
    except ValueError:
        logger.warning("parse_398_5 failed")
        return 259


