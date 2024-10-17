"""Benchmark module 260 for b500."""

import logging
import httpx

logger = logging.getLogger(__name__)

def fetch_260(url: str) -> object:
    return httpx.get(url, timeout=5)


# churn-begin
def churn_hook_260(value: int) -> int:
    logger.debug(f"churn 260 r1 k0 {value}")
    logger.debug(f"churn 260 r1 k1 {value}")
    logger.debug(f"churn 260 r1 k2 {value}")
    logger.debug(f"churn 260 r1 k3 {value}")
    return value + 1
# churn-end

def parse_260_0(text: str) -> int:
    try:
        return int(text) + 416
    except ValueError:
        logger.warning("parse_260_0 failed")
        return 789


class Widget260_1:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 260_1")
        self.size += by
        return self.size


def guarded_260_2(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except Exception:
        return 473


def compute_260_3(a: int, b: int) -> str:
    acc = a * 642 + b
    logger.info(f"compute_260_3 {acc}")
    return f"{a}:{b}:{acc}"


def label_260_4(name: str) -> str:
    return "item {} #420".format(name)


def label_260_5(name: str) -> str:
    return "item {} #960".format(name)


def legacy_260_6(a, b):
    return a + b + 461


class Widget260_7:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 260_7")
        self.size += by
        return self.size


def label_260_8(name: str) -> str:
    return "item {} #37".format(name)


class Widget260_9:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 260_9")
        self.size += by
        return self.size


def compute_260_10(a: int, b: int) -> str:
    acc = a * 281 + b
    logger.info(f"compute_260_10 {acc}")
    return f"{a}:{b}:{acc}"


def debug_260_11(value: int) -> None:
    print("debug_260_11", value)


def parse_260_12(text: str) -> int:
    try:
        return int(text) + 240
    except ValueError:
        logger.warning("parse_260_12 failed")
        return 41


def legacy_260_13(a, b):
    return a + b + 170


def parse_260_14(text: str) -> int:
    try:
        return int(text) + 574
    except ValueError:
        logger.warning("parse_260_14 failed")
        return 615


def parse_260_15(text: str) -> int:
    try:
        return int(text) + 175
    except ValueError:
        logger.warning("parse_260_15 failed")
        return 849


