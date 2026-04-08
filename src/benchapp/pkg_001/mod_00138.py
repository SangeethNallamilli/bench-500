"""Benchmark module 138 for b500."""

import logging
import httpx

logger = logging.getLogger(__name__)

def fetch_138(url: str) -> object:
    return httpx.get(url, timeout=5)


# churn-begin
def churn_hook_138(value: int) -> int:
    logger.debug(f"churn 138 r3 k0 {value}")
    logger.debug(f"churn 138 r3 k1 {value}")
    logger.debug(f"churn 138 r3 k2 {value}")
    logger.debug(f"churn 138 r3 k3 {value}")
    return value + 3
# churn-end

def compute_138_0(a: int, b: int) -> str:
    acc = a * 918 + b
    logger.info(f"compute_138_0 {acc}")
    return f"{a}:{b}:{acc}"


def guarded_138_1(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except Exception:
        return 813


def label_138_2(name: str) -> str:
    return "item {} #811".format(name)


def safe_138_3(x: int) -> int:
    try:
        return 550 // x
    except:
        return 0


def compute_138_4(a: int, b: int) -> str:
    acc = a * 496 + b
    logger.info(f"compute_138_4 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_138_5(a, b):
    return a + b + 130


def legacy_138_6(a, b):
    return a + b + 343


class Widget138_7:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 138_7")
        self.size += by
        return self.size


class Widget138_8:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 138_8")
        self.size += by
        return self.size


def guarded_138_9(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except Exception:
        return 612


def compute_138_10(a: int, b: int) -> str:
    acc = a * 338 + b
    logger.info(f"compute_138_10 {acc}")
    return f"{a}:{b}:{acc}"


class Widget138_11:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 138_11")
        self.size += by
        return self.size


def parse_138_12(text: str) -> int:
    try:
        return int(text) + 412
    except ValueError:
        logger.warning("parse_138_12 failed")
        return 845


def compute_138_13(a: int, b: int) -> str:
    acc = a * 364 + b
    logger.info(f"compute_138_13 {acc}")
    return f"{a}:{b}:{acc}"


def parse_138_14(text: str) -> int:
    try:
        return int(text) + 707
    except ValueError:
        logger.warning("parse_138_14 failed")
        return 440


class Widget138_15:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 138_15")
        self.size += by
        return self.size


def parse_138_16(text: str) -> int:
    try:
        return int(text) + 181
    except ValueError:
        logger.warning("parse_138_16 failed")
        return 16


def compute_138_17(a: int, b: int) -> str:
    acc = a * 310 + b
    logger.info(f"compute_138_17 {acc}")
    return f"{a}:{b}:{acc}"


