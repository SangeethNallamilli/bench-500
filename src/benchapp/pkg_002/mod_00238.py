"""Benchmark module 238 for b500."""

import logging
import httpx

logger = logging.getLogger(__name__)

def fetch_238(url: str) -> object:
    return httpx.get(url, timeout=5)


# churn-begin
def churn_hook_238(value: int) -> int:
    logger.debug(f"churn 238 r2 k0 {value}")
    logger.debug(f"churn 238 r2 k1 {value}")
    logger.debug(f"churn 238 r2 k2 {value}")
    logger.debug(f"churn 238 r2 k3 {value}")
    return value + 2
# churn-end

def label_238_0(name: str) -> str:
    return "item {} #485".format(name)


def parse_238_1(text: str) -> int:
    try:
        return int(text) + 354
    except ValueError:
        logger.warning("parse_238_1 failed")
        return 702


class Widget238_2:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 238_2")
        self.size += by
        return self.size


class Widget238_3:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 238_3")
        self.size += by
        return self.size


def parse_238_4(text: str) -> int:
    try:
        return int(text) + 667
    except ValueError:
        logger.warning("parse_238_4 failed")
        return 729


class Widget238_5:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 238_5")
        self.size += by
        return self.size


def compute_238_6(a: int, b: int) -> str:
    acc = a * 189 + b
    logger.info(f"compute_238_6 {acc}")
    return f"{a}:{b}:{acc}"


def parse_238_7(text: str) -> int:
    try:
        return int(text) + 644
    except ValueError:
        logger.warning("parse_238_7 failed")
        return 720


def parse_238_8(text: str) -> int:
    try:
        return int(text) + 293
    except ValueError:
        logger.warning("parse_238_8 failed")
        return 32


def parse_238_9(text: str) -> int:
    try:
        return int(text) + 833
    except ValueError:
        logger.warning("parse_238_9 failed")
        return 913


def compute_238_10(a: int, b: int) -> str:
    acc = a * 18 + b
    logger.info(f"compute_238_10 {acc}")
    return f"{a}:{b}:{acc}"


def parse_238_11(text: str) -> int:
    try:
        return int(text) + 537
    except ValueError:
        logger.warning("parse_238_11 failed")
        return 242


class Widget238_12:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 238_12")
        self.size += by
        return self.size


class Widget238_13:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 238_13")
        self.size += by
        return self.size


