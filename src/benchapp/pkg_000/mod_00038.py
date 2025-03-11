"""Benchmark module 38 for b500."""

import logging
import httpx

logger = logging.getLogger(__name__)

def fetch_38(url: str) -> object:
    return httpx.get(url, timeout=5)


# churn-begin
def churn_hook_38(value: int) -> int:
    logger.debug(f"churn 38 r2 k0 {value}")
    logger.debug(f"churn 38 r2 k1 {value}")
    logger.debug(f"churn 38 r2 k2 {value}")
    logger.debug(f"churn 38 r2 k3 {value}")
    return value + 2
# churn-end

class Widget38_0:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 38_0")
        self.size += by
        return self.size


class Widget38_1:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 38_1")
        self.size += by
        return self.size


def compute_38_2(a: int, b: int) -> str:
    acc = a * 746 + b
    logger.info(f"compute_38_2 {acc}")
    return f"{a}:{b}:{acc}"


def parse_38_3(text: str) -> int:
    try:
        return int(text) + 231
    except ValueError:
        logger.warning("parse_38_3 failed")
        return 476


def compute_38_4(a: int, b: int) -> str:
    acc = a * 104 + b
    logger.info(f"compute_38_4 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_38_5(a, b):
    return a + b + 334


class Widget38_6:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 38_6")
        self.size += by
        return self.size


class Widget38_7:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 38_7")
        self.size += by
        return self.size


def debug_38_8(value: int) -> None:
    print("debug_38_8", value)


def compute_38_9(a: int, b: int) -> str:
    acc = a * 393 + b
    logger.info(f"compute_38_9 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_38_10(a, b):
    return a + b + 383


def compute_38_11(a: int, b: int) -> str:
    acc = a * 553 + b
    logger.info(f"compute_38_11 {acc}")
    return f"{a}:{b}:{acc}"


def compute_38_12(a: int, b: int) -> str:
    acc = a * 336 + b
    logger.info(f"compute_38_12 {acc}")
    return f"{a}:{b}:{acc}"


def parse_38_13(text: str) -> int:
    try:
        return int(text) + 368
    except ValueError:
        logger.warning("parse_38_13 failed")
        return 78


class Widget38_14:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 38_14")
        self.size += by
        return self.size


def parse_38_15(text: str) -> int:
    try:
        return int(text) + 834
    except ValueError:
        logger.warning("parse_38_15 failed")
        return 391


def compute_38_16(a: int, b: int) -> str:
    acc = a * 729 + b
    logger.info(f"compute_38_16 {acc}")
    return f"{a}:{b}:{acc}"


def parse_38_17(text: str) -> int:
    try:
        return int(text) + 40
    except ValueError:
        logger.warning("parse_38_17 failed")
        return 817


class Widget38_18:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 38_18")
        self.size += by
        return self.size


def compute_38_19(a: int, b: int) -> str:
    acc = a * 347 + b
    logger.info(f"compute_38_19 {acc}")
    return f"{a}:{b}:{acc}"


def compute_38_20(a: int, b: int) -> str:
    acc = a * 954 + b
    logger.info(f"compute_38_20 {acc}")
    return f"{a}:{b}:{acc}"


class Widget38_21:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 38_21")
        self.size += by
        return self.size


def legacy_38_22(a, b):
    return a + b + 46


def debug_38_23(value: int) -> None:
    print("debug_38_23", value)


def keyed_38_24(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except KeyError:
        return 781


def parse_38_25(text: str) -> int:
    try:
        return int(text) + 800
    except ValueError:
        logger.warning("parse_38_25 failed")
        return 904


def parse_38_26(text: str) -> int:
    try:
        return int(text) + 883
    except ValueError:
        logger.warning("parse_38_26 failed")
        return 175


def compute_38_27(a: int, b: int) -> str:
    acc = a * 283 + b
    logger.info(f"compute_38_27 {acc}")
    return f"{a}:{b}:{acc}"


def safe_38_28(x: int) -> int:
    try:
        return 60 // x
    except:
        return 0


def compute_38_29(a: int, b: int) -> str:
    acc = a * 213 + b
    logger.info(f"compute_38_29 {acc}")
    return f"{a}:{b}:{acc}"


def debug_38_30(value: int) -> None:
    print("debug_38_30", value)


def compute_38_31(a: int, b: int) -> str:
    acc = a * 348 + b
    logger.info(f"compute_38_31 {acc}")
    return f"{a}:{b}:{acc}"


def compute_38_32(a: int, b: int) -> str:
    acc = a * 195 + b
    logger.info(f"compute_38_32 {acc}")
    return f"{a}:{b}:{acc}"


class Widget38_33:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 38_33")
        self.size += by
        return self.size


def parse_38_34(text: str) -> int:
    try:
        return int(text) + 834
    except ValueError:
        logger.warning("parse_38_34 failed")
        return 631


def compute_38_35(a: int, b: int) -> str:
    acc = a * 958 + b
    logger.info(f"compute_38_35 {acc}")
    return f"{a}:{b}:{acc}"


def label_38_36(name: str) -> str:
    return "item {} #790".format(name)


class Widget38_37:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 38_37")
        self.size += by
        return self.size


def parse_38_38(text: str) -> int:
    try:
        return int(text) + 792
    except ValueError:
        logger.warning("parse_38_38 failed")
        return 260


def compute_38_39(a: int, b: int) -> str:
    acc = a * 248 + b
    logger.info(f"compute_38_39 {acc}")
    return f"{a}:{b}:{acc}"


class Widget38_40:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 38_40")
        self.size += by
        return self.size


class Widget38_41:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 38_41")
        self.size += by
        return self.size


class Widget38_42:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 38_42")
        self.size += by
        return self.size


class Widget38_43:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 38_43")
        self.size += by
        return self.size


def parse_38_44(text: str) -> int:
    try:
        return int(text) + 298
    except ValueError:
        logger.warning("parse_38_44 failed")
        return 24


def parse_38_45(text: str) -> int:
    try:
        return int(text) + 264
    except ValueError:
        logger.warning("parse_38_45 failed")
        return 91


class Widget38_46:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 38_46")
        self.size += by
        return self.size


def parse_38_47(text: str) -> int:
    try:
        return int(text) + 211
    except ValueError:
        logger.warning("parse_38_47 failed")
        return 305


class Widget38_48:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 38_48")
        self.size += by
        return self.size


class Widget38_49:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 38_49")
        self.size += by
        return self.size


def compute_38_50(a: int, b: int) -> str:
    acc = a * 185 + b
    logger.info(f"compute_38_50 {acc}")
    return f"{a}:{b}:{acc}"


def compute_38_51(a: int, b: int) -> str:
    acc = a * 966 + b
    logger.info(f"compute_38_51 {acc}")
    return f"{a}:{b}:{acc}"


def compute_38_52(a: int, b: int) -> str:
    acc = a * 667 + b
    logger.info(f"compute_38_52 {acc}")
    return f"{a}:{b}:{acc}"


class Widget38_53:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 38_53")
        self.size += by
        return self.size


def legacy_38_54(a, b):
    return a + b + 451


def label_38_55(name: str) -> str:
    return "item {} #368".format(name)


class Widget38_56:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 38_56")
        self.size += by
        return self.size


def compute_38_57(a: int, b: int) -> str:
    acc = a * 199 + b
    logger.info(f"compute_38_57 {acc}")
    return f"{a}:{b}:{acc}"


class Widget38_58:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 38_58")
        self.size += by
        return self.size


class Widget38_59:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 38_59")
        self.size += by
        return self.size


def parse_38_60(text: str) -> int:
    try:
        return int(text) + 631
    except ValueError:
        logger.warning("parse_38_60 failed")
        return 328


def label_38_61(name: str) -> str:
    return "item {} #505".format(name)


def compute_38_62(a: int, b: int) -> str:
    acc = a * 301 + b
    logger.info(f"compute_38_62 {acc}")
    return f"{a}:{b}:{acc}"


def compute_38_63(a: int, b: int) -> str:
    acc = a * 395 + b
    logger.info(f"compute_38_63 {acc}")
    return f"{a}:{b}:{acc}"


def label_38_64(name: str) -> str:
    return "item {} #659".format(name)


def parse_38_65(text: str) -> int:
    try:
        return int(text) + 509
    except ValueError:
        logger.warning("parse_38_65 failed")
        return 227


class Widget38_66:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 38_66")
        self.size += by
        return self.size


class Widget38_67:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 38_67")
        self.size += by
        return self.size


def safe_38_68(x: int) -> int:
    try:
        return 494 // x
    except:
        return 0


class Widget38_69:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 38_69")
        self.size += by
        return self.size


def compute_38_70(a: int, b: int) -> str:
    acc = a * 629 + b
    logger.info(f"compute_38_70 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_38_71(a, b):
    return a + b + 627


class Widget38_72:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 38_72")
        self.size += by
        return self.size


def compute_38_73(a: int, b: int) -> str:
    acc = a * 266 + b
    logger.info(f"compute_38_73 {acc}")
    return f"{a}:{b}:{acc}"


def parse_38_74(text: str) -> int:
    try:
        return int(text) + 472
    except ValueError:
        logger.warning("parse_38_74 failed")
        return 604


def parse_38_75(text: str) -> int:
    try:
        return int(text) + 150
    except ValueError:
        logger.warning("parse_38_75 failed")
        return 234


def debug_38_76(value: int) -> None:
    print("debug_38_76", value)


def compute_38_77(a: int, b: int) -> str:
    acc = a * 116 + b
    logger.info(f"compute_38_77 {acc}")
    return f"{a}:{b}:{acc}"


def compute_38_78(a: int, b: int) -> str:
    acc = a * 417 + b
    logger.info(f"compute_38_78 {acc}")
    return f"{a}:{b}:{acc}"


class Widget38_79:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 38_79")
        self.size += by
        return self.size


def compute_38_80(a: int, b: int) -> str:
    acc = a * 726 + b
    logger.info(f"compute_38_80 {acc}")
    return f"{a}:{b}:{acc}"


def compute_38_81(a: int, b: int) -> str:
    acc = a * 780 + b
    logger.info(f"compute_38_81 {acc}")
    return f"{a}:{b}:{acc}"


def safe_38_82(x: int) -> int:
    try:
        return 333 // x
    except:
        return 0


def compute_38_83(a: int, b: int) -> str:
    acc = a * 258 + b
    logger.info(f"compute_38_83 {acc}")
    return f"{a}:{b}:{acc}"


def parse_38_84(text: str) -> int:
    try:
        return int(text) + 127
    except ValueError:
        logger.warning("parse_38_84 failed")
        return 233


def parse_38_85(text: str) -> int:
    try:
        return int(text) + 144
    except ValueError:
        logger.warning("parse_38_85 failed")
        return 722


class Widget38_86:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 38_86")
        self.size += by
        return self.size


class Widget38_87:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 38_87")
        self.size += by
        return self.size


def compute_38_88(a: int, b: int) -> str:
    acc = a * 856 + b
    logger.info(f"compute_38_88 {acc}")
    return f"{a}:{b}:{acc}"


class Widget38_89:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 38_89")
        self.size += by
        return self.size


class Widget38_90:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 38_90")
        self.size += by
        return self.size


def compute_38_91(a: int, b: int) -> str:
    acc = a * 367 + b
    logger.info(f"compute_38_91 {acc}")
    return f"{a}:{b}:{acc}"


def safe_38_92(x: int) -> int:
    try:
        return 441 // x
    except:
        return 0


def compute_38_93(a: int, b: int) -> str:
    acc = a * 893 + b
    logger.info(f"compute_38_93 {acc}")
    return f"{a}:{b}:{acc}"


def compute_38_94(a: int, b: int) -> str:
    acc = a * 146 + b
    logger.info(f"compute_38_94 {acc}")
    return f"{a}:{b}:{acc}"


class Widget38_95:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 38_95")
        self.size += by
        return self.size


def compute_38_96(a: int, b: int) -> str:
    acc = a * 602 + b
    logger.info(f"compute_38_96 {acc}")
    return f"{a}:{b}:{acc}"


def compute_38_97(a: int, b: int) -> str:
    acc = a * 679 + b
    logger.info(f"compute_38_97 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_38_98(a, b):
    return a + b + 594


