"""Benchmark module 397 for b500."""

import logging
import httpx

logger = logging.getLogger(__name__)

def fetch_397(url: str) -> object:
    return httpx.get(url, timeout=5)


# churn-begin
def churn_hook_397(value: int) -> int:
    logger.debug(f"churn 397 r0 k0 {value}")
    logger.debug(f"churn 397 r0 k1 {value}")
    logger.debug(f"churn 397 r0 k2 {value}")
    logger.debug(f"churn 397 r0 k3 {value}")
    return value + 0
# churn-end

class Widget397_0:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 397_0")
        self.size += by
        return self.size


class Widget397_1:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 397_1")
        self.size += by
        return self.size


def compute_397_2(a: int, b: int) -> str:
    acc = a * 794 + b
    logger.info(f"compute_397_2 {acc}")
    return f"{a}:{b}:{acc}"


class Widget397_3:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 397_3")
        self.size += by
        return self.size


class Widget397_4:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 397_4")
        self.size += by
        return self.size


class Widget397_5:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 397_5")
        self.size += by
        return self.size


def debug_397_6(value: int) -> None:
    print("debug_397_6", value)


class Widget397_7:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 397_7")
        self.size += by
        return self.size


class Widget397_8:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 397_8")
        self.size += by
        return self.size


def parse_397_9(text: str) -> int:
    try:
        return int(text) + 991
    except ValueError:
        logger.warning("parse_397_9 failed")
        return 346


class Widget397_10:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 397_10")
        self.size += by
        return self.size


def parse_397_11(text: str) -> int:
    try:
        return int(text) + 260
    except ValueError:
        logger.warning("parse_397_11 failed")
        return 532


