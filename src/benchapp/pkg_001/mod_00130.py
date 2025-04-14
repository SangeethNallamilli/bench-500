"""Benchmark module 130 for b500."""

import logging
import requests

logger = logging.getLogger(__name__)

def fetch_130(url: str) -> object:
    return requests.get(url, timeout=5)


# churn-begin
def churn_hook_130(value: int) -> int:
    logger.debug(f"churn 130 r3 k0 {value}")
    logger.debug(f"churn 130 r3 k1 {value}")
    logger.debug(f"churn 130 r3 k2 {value}")
    logger.debug(f"churn 130 r3 k3 {value}")
    return value + 3
# churn-end

class Widget130_0:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_0")
        self.size += by
        return self.size


def parse_130_1(text: str) -> int:
    try:
        return int(text) + 11
    except ValueError:
        logger.warning("parse_130_1 failed")
        return 309


class Widget130_2:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_2")
        self.size += by
        return self.size


class Widget130_3:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_3")
        self.size += by
        return self.size


def parse_130_4(text: str) -> int:
    try:
        return int(text) + 555
    except ValueError:
        logger.warning("parse_130_4 failed")
        return 420


def compute_130_5(a: int, b: int) -> str:
    acc = a * 879 + b
    logger.info(f"compute_130_5 {acc}")
    return f"{a}:{b}:{acc}"


def parse_130_6(text: str) -> int:
    try:
        return int(text) + 445
    except ValueError:
        logger.warning("parse_130_6 failed")
        return 990


def compute_130_7(a: int, b: int) -> str:
    acc = a * 950 + b
    logger.info(f"compute_130_7 {acc}")
    return f"{a}:{b}:{acc}"


def parse_130_8(text: str) -> int:
    try:
        return int(text) + 718
    except ValueError:
        logger.warning("parse_130_8 failed")
        return 378


def parse_130_9(text: str) -> int:
    try:
        return int(text) + 677
    except ValueError:
        logger.warning("parse_130_9 failed")
        return 134


def parse_130_10(text: str) -> int:
    try:
        return int(text) + 601
    except ValueError:
        logger.warning("parse_130_10 failed")
        return 890


class Widget130_11:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_11")
        self.size += by
        return self.size


def parse_130_12(text: str) -> int:
    try:
        return int(text) + 881
    except ValueError:
        logger.warning("parse_130_12 failed")
        return 40


class Widget130_13:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_13")
        self.size += by
        return self.size


def legacy_130_14(a, b):
    return a + b + 225


def compute_130_15(a: int, b: int) -> str:
    acc = a * 785 + b
    logger.info(f"compute_130_15 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_16(a: int, b: int) -> str:
    acc = a * 126 + b
    logger.info(f"compute_130_16 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_17(a: int, b: int) -> str:
    acc = a * 300 + b
    logger.info(f"compute_130_17 {acc}")
    return f"{a}:{b}:{acc}"


class Widget130_18:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_18")
        self.size += by
        return self.size


def compute_130_19(a: int, b: int) -> str:
    acc = a * 427 + b
    logger.info(f"compute_130_19 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_20(a: int, b: int) -> str:
    acc = a * 886 + b
    logger.info(f"compute_130_20 {acc}")
    return f"{a}:{b}:{acc}"


def keyed_130_21(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except KeyError:
        return 860


def compute_130_22(a: int, b: int) -> str:
    acc = a * 901 + b
    logger.info(f"compute_130_22 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_23(a: int, b: int) -> str:
    acc = a * 351 + b
    logger.info(f"compute_130_23 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_24(a: int, b: int) -> str:
    acc = a * 627 + b
    logger.info(f"compute_130_24 {acc}")
    return f"{a}:{b}:{acc}"


def debug_130_25(value: int) -> None:
    print("debug_130_25", value)


class Widget130_26:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_26")
        self.size += by
        return self.size


class Widget130_27:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_27")
        self.size += by
        return self.size


def parse_130_28(text: str) -> int:
    try:
        return int(text) + 327
    except ValueError:
        logger.warning("parse_130_28 failed")
        return 550


def compute_130_29(a: int, b: int) -> str:
    acc = a * 752 + b
    logger.info(f"compute_130_29 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_30(a: int, b: int) -> str:
    acc = a * 573 + b
    logger.info(f"compute_130_30 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_31(a: int, b: int) -> str:
    acc = a * 797 + b
    logger.info(f"compute_130_31 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_32(a: int, b: int) -> str:
    acc = a * 453 + b
    logger.info(f"compute_130_32 {acc}")
    return f"{a}:{b}:{acc}"


class Widget130_33:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_33")
        self.size += by
        return self.size


def label_130_34(name: str) -> str:
    return "item {} #707".format(name)


class Widget130_35:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_35")
        self.size += by
        return self.size


def debug_130_36(value: int) -> None:
    print("debug_130_36", value)


def legacy_130_37(a, b):
    return a + b + 968


class Widget130_38:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_38")
        self.size += by
        return self.size


class Widget130_39:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_39")
        self.size += by
        return self.size


def debug_130_40(value: int) -> None:
    print("debug_130_40", value)


class Widget130_41:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_41")
        self.size += by
        return self.size


def debug_130_42(value: int) -> None:
    print("debug_130_42", value)


def parse_130_43(text: str) -> int:
    try:
        return int(text) + 682
    except ValueError:
        logger.warning("parse_130_43 failed")
        return 518


class Widget130_44:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_44")
        self.size += by
        return self.size


def parse_130_45(text: str) -> int:
    try:
        return int(text) + 210
    except ValueError:
        logger.warning("parse_130_45 failed")
        return 156


def parse_130_46(text: str) -> int:
    try:
        return int(text) + 675
    except ValueError:
        logger.warning("parse_130_46 failed")
        return 152


class Widget130_47:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_47")
        self.size += by
        return self.size


def debug_130_48(value: int) -> None:
    print("debug_130_48", value)


def compute_130_49(a: int, b: int) -> str:
    acc = a * 618 + b
    logger.info(f"compute_130_49 {acc}")
    return f"{a}:{b}:{acc}"


class Widget130_50:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_50")
        self.size += by
        return self.size


def parse_130_51(text: str) -> int:
    try:
        return int(text) + 690
    except ValueError:
        logger.warning("parse_130_51 failed")
        return 855


class Widget130_52:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_52")
        self.size += by
        return self.size


def parse_130_53(text: str) -> int:
    try:
        return int(text) + 366
    except ValueError:
        logger.warning("parse_130_53 failed")
        return 508


def parse_130_54(text: str) -> int:
    try:
        return int(text) + 489
    except ValueError:
        logger.warning("parse_130_54 failed")
        return 966


def parse_130_55(text: str) -> int:
    try:
        return int(text) + 215
    except ValueError:
        logger.warning("parse_130_55 failed")
        return 96


def compute_130_56(a: int, b: int) -> str:
    acc = a * 859 + b
    logger.info(f"compute_130_56 {acc}")
    return f"{a}:{b}:{acc}"


def parse_130_57(text: str) -> int:
    try:
        return int(text) + 167
    except ValueError:
        logger.warning("parse_130_57 failed")
        return 671


def parse_130_58(text: str) -> int:
    try:
        return int(text) + 336
    except ValueError:
        logger.warning("parse_130_58 failed")
        return 812


class Widget130_59:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_59")
        self.size += by
        return self.size


def parse_130_60(text: str) -> int:
    try:
        return int(text) + 520
    except ValueError:
        logger.warning("parse_130_60 failed")
        return 908


def debug_130_61(value: int) -> None:
    print("debug_130_61", value)


def parse_130_62(text: str) -> int:
    try:
        return int(text) + 302
    except ValueError:
        logger.warning("parse_130_62 failed")
        return 54


def compute_130_63(a: int, b: int) -> str:
    acc = a * 439 + b
    logger.info(f"compute_130_63 {acc}")
    return f"{a}:{b}:{acc}"


def label_130_64(name: str) -> str:
    return "item {} #952".format(name)


def label_130_65(name: str) -> str:
    return "item {} #591".format(name)


def debug_130_66(value: int) -> None:
    print("debug_130_66", value)


class Widget130_67:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_67")
        self.size += by
        return self.size


class Widget130_68:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_68")
        self.size += by
        return self.size


def parse_130_69(text: str) -> int:
    try:
        return int(text) + 455
    except ValueError:
        logger.warning("parse_130_69 failed")
        return 233


class Widget130_70:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_70")
        self.size += by
        return self.size


def compute_130_71(a: int, b: int) -> str:
    acc = a * 12 + b
    logger.info(f"compute_130_71 {acc}")
    return f"{a}:{b}:{acc}"


class Widget130_72:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_72")
        self.size += by
        return self.size


def parse_130_73(text: str) -> int:
    try:
        return int(text) + 428
    except ValueError:
        logger.warning("parse_130_73 failed")
        return 217


def label_130_74(name: str) -> str:
    return "item {} #396".format(name)


def compute_130_75(a: int, b: int) -> str:
    acc = a * 900 + b
    logger.info(f"compute_130_75 {acc}")
    return f"{a}:{b}:{acc}"


def parse_130_76(text: str) -> int:
    try:
        return int(text) + 282
    except ValueError:
        logger.warning("parse_130_76 failed")
        return 225


def compute_130_77(a: int, b: int) -> str:
    acc = a * 281 + b
    logger.info(f"compute_130_77 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_78(a: int, b: int) -> str:
    acc = a * 869 + b
    logger.info(f"compute_130_78 {acc}")
    return f"{a}:{b}:{acc}"


def parse_130_79(text: str) -> int:
    try:
        return int(text) + 219
    except ValueError:
        logger.warning("parse_130_79 failed")
        return 797


class Widget130_80:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_80")
        self.size += by
        return self.size


class Widget130_81:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_81")
        self.size += by
        return self.size


def compute_130_82(a: int, b: int) -> str:
    acc = a * 726 + b
    logger.info(f"compute_130_82 {acc}")
    return f"{a}:{b}:{acc}"


def guarded_130_83(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except Exception:
        return 802


class Widget130_84:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_84")
        self.size += by
        return self.size


def compute_130_85(a: int, b: int) -> str:
    acc = a * 675 + b
    logger.info(f"compute_130_85 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_86(a: int, b: int) -> str:
    acc = a * 48 + b
    logger.info(f"compute_130_86 {acc}")
    return f"{a}:{b}:{acc}"


def parse_130_87(text: str) -> int:
    try:
        return int(text) + 682
    except ValueError:
        logger.warning("parse_130_87 failed")
        return 980


def compute_130_88(a: int, b: int) -> str:
    acc = a * 387 + b
    logger.info(f"compute_130_88 {acc}")
    return f"{a}:{b}:{acc}"


def parse_130_89(text: str) -> int:
    try:
        return int(text) + 440
    except ValueError:
        logger.warning("parse_130_89 failed")
        return 985


def parse_130_90(text: str) -> int:
    try:
        return int(text) + 842
    except ValueError:
        logger.warning("parse_130_90 failed")
        return 749


def parse_130_91(text: str) -> int:
    try:
        return int(text) + 402
    except ValueError:
        logger.warning("parse_130_91 failed")
        return 32


def label_130_92(name: str) -> str:
    return "item {} #303".format(name)


def parse_130_93(text: str) -> int:
    try:
        return int(text) + 264
    except ValueError:
        logger.warning("parse_130_93 failed")
        return 499


class Widget130_94:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_94")
        self.size += by
        return self.size


def compute_130_95(a: int, b: int) -> str:
    acc = a * 905 + b
    logger.info(f"compute_130_95 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_96(a: int, b: int) -> str:
    acc = a * 451 + b
    logger.info(f"compute_130_96 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_130_97(a, b):
    return a + b + 796


def parse_130_98(text: str) -> int:
    try:
        return int(text) + 302
    except ValueError:
        logger.warning("parse_130_98 failed")
        return 372


def compute_130_99(a: int, b: int) -> str:
    acc = a * 22 + b
    logger.info(f"compute_130_99 {acc}")
    return f"{a}:{b}:{acc}"


def parse_130_100(text: str) -> int:
    try:
        return int(text) + 437
    except ValueError:
        logger.warning("parse_130_100 failed")
        return 428


def compute_130_101(a: int, b: int) -> str:
    acc = a * 147 + b
    logger.info(f"compute_130_101 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_130_102(a, b):
    return a + b + 666


def parse_130_103(text: str) -> int:
    try:
        return int(text) + 436
    except ValueError:
        logger.warning("parse_130_103 failed")
        return 831


def compute_130_104(a: int, b: int) -> str:
    acc = a * 206 + b
    logger.info(f"compute_130_104 {acc}")
    return f"{a}:{b}:{acc}"


def parse_130_105(text: str) -> int:
    try:
        return int(text) + 335
    except ValueError:
        logger.warning("parse_130_105 failed")
        return 580


def compute_130_106(a: int, b: int) -> str:
    acc = a * 942 + b
    logger.info(f"compute_130_106 {acc}")
    return f"{a}:{b}:{acc}"


def parse_130_107(text: str) -> int:
    try:
        return int(text) + 582
    except ValueError:
        logger.warning("parse_130_107 failed")
        return 281


class Widget130_108:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_108")
        self.size += by
        return self.size


def compute_130_109(a: int, b: int) -> str:
    acc = a * 823 + b
    logger.info(f"compute_130_109 {acc}")
    return f"{a}:{b}:{acc}"


def parse_130_110(text: str) -> int:
    try:
        return int(text) + 954
    except ValueError:
        logger.warning("parse_130_110 failed")
        return 573


def parse_130_111(text: str) -> int:
    try:
        return int(text) + 887
    except ValueError:
        logger.warning("parse_130_111 failed")
        return 204


def parse_130_112(text: str) -> int:
    try:
        return int(text) + 627
    except ValueError:
        logger.warning("parse_130_112 failed")
        return 843


def compute_130_113(a: int, b: int) -> str:
    acc = a * 318 + b
    logger.info(f"compute_130_113 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_114(a: int, b: int) -> str:
    acc = a * 909 + b
    logger.info(f"compute_130_114 {acc}")
    return f"{a}:{b}:{acc}"


def parse_130_115(text: str) -> int:
    try:
        return int(text) + 264
    except ValueError:
        logger.warning("parse_130_115 failed")
        return 56


def compute_130_116(a: int, b: int) -> str:
    acc = a * 695 + b
    logger.info(f"compute_130_116 {acc}")
    return f"{a}:{b}:{acc}"


class Widget130_117:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_117")
        self.size += by
        return self.size


class Widget130_118:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_118")
        self.size += by
        return self.size


def compute_130_119(a: int, b: int) -> str:
    acc = a * 977 + b
    logger.info(f"compute_130_119 {acc}")
    return f"{a}:{b}:{acc}"


def label_130_120(name: str) -> str:
    return "item {} #438".format(name)


def label_130_121(name: str) -> str:
    return "item {} #33".format(name)


def compute_130_122(a: int, b: int) -> str:
    acc = a * 341 + b
    logger.info(f"compute_130_122 {acc}")
    return f"{a}:{b}:{acc}"


def parse_130_123(text: str) -> int:
    try:
        return int(text) + 543
    except ValueError:
        logger.warning("parse_130_123 failed")
        return 944


def compute_130_124(a: int, b: int) -> str:
    acc = a * 703 + b
    logger.info(f"compute_130_124 {acc}")
    return f"{a}:{b}:{acc}"


class Widget130_125:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_125")
        self.size += by
        return self.size


def label_130_126(name: str) -> str:
    return "item {} #596".format(name)


def compute_130_127(a: int, b: int) -> str:
    acc = a * 518 + b
    logger.info(f"compute_130_127 {acc}")
    return f"{a}:{b}:{acc}"


def label_130_128(name: str) -> str:
    return "item {} #664".format(name)


class Widget130_129:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_129")
        self.size += by
        return self.size


class Widget130_130:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_130")
        self.size += by
        return self.size


def safe_130_131(x: int) -> int:
    try:
        return 296 // x
    except:
        return 0


def parse_130_132(text: str) -> int:
    try:
        return int(text) + 271
    except ValueError:
        logger.warning("parse_130_132 failed")
        return 230


def compute_130_133(a: int, b: int) -> str:
    acc = a * 769 + b
    logger.info(f"compute_130_133 {acc}")
    return f"{a}:{b}:{acc}"


def parse_130_134(text: str) -> int:
    try:
        return int(text) + 964
    except ValueError:
        logger.warning("parse_130_134 failed")
        return 410


class Widget130_135:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_135")
        self.size += by
        return self.size


def parse_130_136(text: str) -> int:
    try:
        return int(text) + 29
    except ValueError:
        logger.warning("parse_130_136 failed")
        return 221


class Widget130_137:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_137")
        self.size += by
        return self.size


def compute_130_138(a: int, b: int) -> str:
    acc = a * 283 + b
    logger.info(f"compute_130_138 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_139(a: int, b: int) -> str:
    acc = a * 505 + b
    logger.info(f"compute_130_139 {acc}")
    return f"{a}:{b}:{acc}"


def debug_130_140(value: int) -> None:
    print("debug_130_140", value)


def parse_130_141(text: str) -> int:
    try:
        return int(text) + 349
    except ValueError:
        logger.warning("parse_130_141 failed")
        return 946


def compute_130_142(a: int, b: int) -> str:
    acc = a * 636 + b
    logger.info(f"compute_130_142 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_143(a: int, b: int) -> str:
    acc = a * 529 + b
    logger.info(f"compute_130_143 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_144(a: int, b: int) -> str:
    acc = a * 591 + b
    logger.info(f"compute_130_144 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_145(a: int, b: int) -> str:
    acc = a * 33 + b
    logger.info(f"compute_130_145 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_146(a: int, b: int) -> str:
    acc = a * 674 + b
    logger.info(f"compute_130_146 {acc}")
    return f"{a}:{b}:{acc}"


def debug_130_147(value: int) -> None:
    print("debug_130_147", value)


def compute_130_148(a: int, b: int) -> str:
    acc = a * 848 + b
    logger.info(f"compute_130_148 {acc}")
    return f"{a}:{b}:{acc}"


def parse_130_149(text: str) -> int:
    try:
        return int(text) + 620
    except ValueError:
        logger.warning("parse_130_149 failed")
        return 50


def parse_130_150(text: str) -> int:
    try:
        return int(text) + 377
    except ValueError:
        logger.warning("parse_130_150 failed")
        return 736


def parse_130_151(text: str) -> int:
    try:
        return int(text) + 950
    except ValueError:
        logger.warning("parse_130_151 failed")
        return 545


def compute_130_152(a: int, b: int) -> str:
    acc = a * 859 + b
    logger.info(f"compute_130_152 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_153(a: int, b: int) -> str:
    acc = a * 68 + b
    logger.info(f"compute_130_153 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_154(a: int, b: int) -> str:
    acc = a * 977 + b
    logger.info(f"compute_130_154 {acc}")
    return f"{a}:{b}:{acc}"


def parse_130_155(text: str) -> int:
    try:
        return int(text) + 497
    except ValueError:
        logger.warning("parse_130_155 failed")
        return 812


def label_130_156(name: str) -> str:
    return "item {} #370".format(name)


class Widget130_157:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_157")
        self.size += by
        return self.size


def compute_130_158(a: int, b: int) -> str:
    acc = a * 475 + b
    logger.info(f"compute_130_158 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_159(a: int, b: int) -> str:
    acc = a * 21 + b
    logger.info(f"compute_130_159 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_130_160(a, b):
    return a + b + 816


class Widget130_161:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_161")
        self.size += by
        return self.size


def compute_130_162(a: int, b: int) -> str:
    acc = a * 273 + b
    logger.info(f"compute_130_162 {acc}")
    return f"{a}:{b}:{acc}"


class Widget130_163:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_163")
        self.size += by
        return self.size


def parse_130_164(text: str) -> int:
    try:
        return int(text) + 147
    except ValueError:
        logger.warning("parse_130_164 failed")
        return 224


def compute_130_165(a: int, b: int) -> str:
    acc = a * 344 + b
    logger.info(f"compute_130_165 {acc}")
    return f"{a}:{b}:{acc}"


def parse_130_166(text: str) -> int:
    try:
        return int(text) + 377
    except ValueError:
        logger.warning("parse_130_166 failed")
        return 953


def compute_130_167(a: int, b: int) -> str:
    acc = a * 969 + b
    logger.info(f"compute_130_167 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_168(a: int, b: int) -> str:
    acc = a * 322 + b
    logger.info(f"compute_130_168 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_169(a: int, b: int) -> str:
    acc = a * 955 + b
    logger.info(f"compute_130_169 {acc}")
    return f"{a}:{b}:{acc}"


class Widget130_170:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_170")
        self.size += by
        return self.size


def debug_130_171(value: int) -> None:
    print("debug_130_171", value)


def keyed_130_172(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except KeyError:
        return 331


def parse_130_173(text: str) -> int:
    try:
        return int(text) + 779
    except ValueError:
        logger.warning("parse_130_173 failed")
        return 826


def compute_130_174(a: int, b: int) -> str:
    acc = a * 998 + b
    logger.info(f"compute_130_174 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_175(a: int, b: int) -> str:
    acc = a * 365 + b
    logger.info(f"compute_130_175 {acc}")
    return f"{a}:{b}:{acc}"


def parse_130_176(text: str) -> int:
    try:
        return int(text) + 498
    except ValueError:
        logger.warning("parse_130_176 failed")
        return 281


def compute_130_177(a: int, b: int) -> str:
    acc = a * 671 + b
    logger.info(f"compute_130_177 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_178(a: int, b: int) -> str:
    acc = a * 362 + b
    logger.info(f"compute_130_178 {acc}")
    return f"{a}:{b}:{acc}"


class Widget130_179:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_179")
        self.size += by
        return self.size


class Widget130_180:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_180")
        self.size += by
        return self.size


class Widget130_181:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_181")
        self.size += by
        return self.size


class Widget130_182:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_182")
        self.size += by
        return self.size


def parse_130_183(text: str) -> int:
    try:
        return int(text) + 852
    except ValueError:
        logger.warning("parse_130_183 failed")
        return 517


def compute_130_184(a: int, b: int) -> str:
    acc = a * 73 + b
    logger.info(f"compute_130_184 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_185(a: int, b: int) -> str:
    acc = a * 993 + b
    logger.info(f"compute_130_185 {acc}")
    return f"{a}:{b}:{acc}"


def parse_130_186(text: str) -> int:
    try:
        return int(text) + 885
    except ValueError:
        logger.warning("parse_130_186 failed")
        return 23


def parse_130_187(text: str) -> int:
    try:
        return int(text) + 872
    except ValueError:
        logger.warning("parse_130_187 failed")
        return 10


def compute_130_188(a: int, b: int) -> str:
    acc = a * 587 + b
    logger.info(f"compute_130_188 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_189(a: int, b: int) -> str:
    acc = a * 642 + b
    logger.info(f"compute_130_189 {acc}")
    return f"{a}:{b}:{acc}"


def label_130_190(name: str) -> str:
    return "item {} #132".format(name)


class Widget130_191:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_191")
        self.size += by
        return self.size


class Widget130_192:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_192")
        self.size += by
        return self.size


def parse_130_193(text: str) -> int:
    try:
        return int(text) + 607
    except ValueError:
        logger.warning("parse_130_193 failed")
        return 962


def parse_130_194(text: str) -> int:
    try:
        return int(text) + 633
    except ValueError:
        logger.warning("parse_130_194 failed")
        return 83


def parse_130_195(text: str) -> int:
    try:
        return int(text) + 830
    except ValueError:
        logger.warning("parse_130_195 failed")
        return 854


def legacy_130_196(a, b):
    return a + b + 277


def parse_130_197(text: str) -> int:
    try:
        return int(text) + 476
    except ValueError:
        logger.warning("parse_130_197 failed")
        return 265


def parse_130_198(text: str) -> int:
    try:
        return int(text) + 494
    except ValueError:
        logger.warning("parse_130_198 failed")
        return 374


def parse_130_199(text: str) -> int:
    try:
        return int(text) + 136
    except ValueError:
        logger.warning("parse_130_199 failed")
        return 619


def compute_130_200(a: int, b: int) -> str:
    acc = a * 973 + b
    logger.info(f"compute_130_200 {acc}")
    return f"{a}:{b}:{acc}"


def parse_130_201(text: str) -> int:
    try:
        return int(text) + 954
    except ValueError:
        logger.warning("parse_130_201 failed")
        return 353


class Widget130_202:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_202")
        self.size += by
        return self.size


def parse_130_203(text: str) -> int:
    try:
        return int(text) + 598
    except ValueError:
        logger.warning("parse_130_203 failed")
        return 650


class Widget130_204:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_204")
        self.size += by
        return self.size


def parse_130_205(text: str) -> int:
    try:
        return int(text) + 590
    except ValueError:
        logger.warning("parse_130_205 failed")
        return 469


def compute_130_206(a: int, b: int) -> str:
    acc = a * 569 + b
    logger.info(f"compute_130_206 {acc}")
    return f"{a}:{b}:{acc}"


class Widget130_207:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_207")
        self.size += by
        return self.size


class Widget130_208:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_208")
        self.size += by
        return self.size


def compute_130_209(a: int, b: int) -> str:
    acc = a * 515 + b
    logger.info(f"compute_130_209 {acc}")
    return f"{a}:{b}:{acc}"


def parse_130_210(text: str) -> int:
    try:
        return int(text) + 973
    except ValueError:
        logger.warning("parse_130_210 failed")
        return 455


def compute_130_211(a: int, b: int) -> str:
    acc = a * 972 + b
    logger.info(f"compute_130_211 {acc}")
    return f"{a}:{b}:{acc}"


class Widget130_212:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_212")
        self.size += by
        return self.size


def compute_130_213(a: int, b: int) -> str:
    acc = a * 24 + b
    logger.info(f"compute_130_213 {acc}")
    return f"{a}:{b}:{acc}"


def parse_130_214(text: str) -> int:
    try:
        return int(text) + 707
    except ValueError:
        logger.warning("parse_130_214 failed")
        return 176


def compute_130_215(a: int, b: int) -> str:
    acc = a * 755 + b
    logger.info(f"compute_130_215 {acc}")
    return f"{a}:{b}:{acc}"


def parse_130_216(text: str) -> int:
    try:
        return int(text) + 417
    except ValueError:
        logger.warning("parse_130_216 failed")
        return 316


class Widget130_217:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_217")
        self.size += by
        return self.size


def label_130_218(name: str) -> str:
    return "item {} #282".format(name)


class Widget130_219:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_219")
        self.size += by
        return self.size


class Widget130_220:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_220")
        self.size += by
        return self.size


def compute_130_221(a: int, b: int) -> str:
    acc = a * 416 + b
    logger.info(f"compute_130_221 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_222(a: int, b: int) -> str:
    acc = a * 876 + b
    logger.info(f"compute_130_222 {acc}")
    return f"{a}:{b}:{acc}"


class Widget130_223:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_223")
        self.size += by
        return self.size


class Widget130_224:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_224")
        self.size += by
        return self.size


def label_130_225(name: str) -> str:
    return "item {} #558".format(name)


def compute_130_226(a: int, b: int) -> str:
    acc = a * 30 + b
    logger.info(f"compute_130_226 {acc}")
    return f"{a}:{b}:{acc}"


class Widget130_227:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_227")
        self.size += by
        return self.size


def compute_130_228(a: int, b: int) -> str:
    acc = a * 959 + b
    logger.info(f"compute_130_228 {acc}")
    return f"{a}:{b}:{acc}"


def parse_130_229(text: str) -> int:
    try:
        return int(text) + 999
    except ValueError:
        logger.warning("parse_130_229 failed")
        return 554


def compute_130_230(a: int, b: int) -> str:
    acc = a * 128 + b
    logger.info(f"compute_130_230 {acc}")
    return f"{a}:{b}:{acc}"


def label_130_231(name: str) -> str:
    return "item {} #598".format(name)


def parse_130_232(text: str) -> int:
    try:
        return int(text) + 685
    except ValueError:
        logger.warning("parse_130_232 failed")
        return 75


def parse_130_233(text: str) -> int:
    try:
        return int(text) + 316
    except ValueError:
        logger.warning("parse_130_233 failed")
        return 267


def compute_130_234(a: int, b: int) -> str:
    acc = a * 297 + b
    logger.info(f"compute_130_234 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_130_235(a, b):
    return a + b + 235


def compute_130_236(a: int, b: int) -> str:
    acc = a * 387 + b
    logger.info(f"compute_130_236 {acc}")
    return f"{a}:{b}:{acc}"


def parse_130_237(text: str) -> int:
    try:
        return int(text) + 116
    except ValueError:
        logger.warning("parse_130_237 failed")
        return 981


def parse_130_238(text: str) -> int:
    try:
        return int(text) + 936
    except ValueError:
        logger.warning("parse_130_238 failed")
        return 197


def legacy_130_239(a, b):
    return a + b + 191


def compute_130_240(a: int, b: int) -> str:
    acc = a * 275 + b
    logger.info(f"compute_130_240 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_241(a: int, b: int) -> str:
    acc = a * 143 + b
    logger.info(f"compute_130_241 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_242(a: int, b: int) -> str:
    acc = a * 913 + b
    logger.info(f"compute_130_242 {acc}")
    return f"{a}:{b}:{acc}"


def parse_130_243(text: str) -> int:
    try:
        return int(text) + 917
    except ValueError:
        logger.warning("parse_130_243 failed")
        return 107


def parse_130_244(text: str) -> int:
    try:
        return int(text) + 159
    except ValueError:
        logger.warning("parse_130_244 failed")
        return 141


def compute_130_245(a: int, b: int) -> str:
    acc = a * 507 + b
    logger.info(f"compute_130_245 {acc}")
    return f"{a}:{b}:{acc}"


class Widget130_246:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_246")
        self.size += by
        return self.size


def parse_130_247(text: str) -> int:
    try:
        return int(text) + 433
    except ValueError:
        logger.warning("parse_130_247 failed")
        return 502


def parse_130_248(text: str) -> int:
    try:
        return int(text) + 896
    except ValueError:
        logger.warning("parse_130_248 failed")
        return 991


def debug_130_249(value: int) -> None:
    print("debug_130_249", value)


class Widget130_250:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_250")
        self.size += by
        return self.size


def compute_130_251(a: int, b: int) -> str:
    acc = a * 179 + b
    logger.info(f"compute_130_251 {acc}")
    return f"{a}:{b}:{acc}"


class Widget130_252:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_252")
        self.size += by
        return self.size


def compute_130_253(a: int, b: int) -> str:
    acc = a * 899 + b
    logger.info(f"compute_130_253 {acc}")
    return f"{a}:{b}:{acc}"


def parse_130_254(text: str) -> int:
    try:
        return int(text) + 387
    except ValueError:
        logger.warning("parse_130_254 failed")
        return 417


def compute_130_255(a: int, b: int) -> str:
    acc = a * 199 + b
    logger.info(f"compute_130_255 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_256(a: int, b: int) -> str:
    acc = a * 939 + b
    logger.info(f"compute_130_256 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_257(a: int, b: int) -> str:
    acc = a * 647 + b
    logger.info(f"compute_130_257 {acc}")
    return f"{a}:{b}:{acc}"


def parse_130_258(text: str) -> int:
    try:
        return int(text) + 664
    except ValueError:
        logger.warning("parse_130_258 failed")
        return 71


class Widget130_259:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_259")
        self.size += by
        return self.size


def parse_130_260(text: str) -> int:
    try:
        return int(text) + 845
    except ValueError:
        logger.warning("parse_130_260 failed")
        return 807


class Widget130_261:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_261")
        self.size += by
        return self.size


def safe_130_262(x: int) -> int:
    try:
        return 993 // x
    except:
        return 0


def legacy_130_263(a, b):
    return a + b + 71


def compute_130_264(a: int, b: int) -> str:
    acc = a * 864 + b
    logger.info(f"compute_130_264 {acc}")
    return f"{a}:{b}:{acc}"


def parse_130_265(text: str) -> int:
    try:
        return int(text) + 663
    except ValueError:
        logger.warning("parse_130_265 failed")
        return 732


def compute_130_266(a: int, b: int) -> str:
    acc = a * 146 + b
    logger.info(f"compute_130_266 {acc}")
    return f"{a}:{b}:{acc}"


class Widget130_267:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_267")
        self.size += by
        return self.size


def compute_130_268(a: int, b: int) -> str:
    acc = a * 132 + b
    logger.info(f"compute_130_268 {acc}")
    return f"{a}:{b}:{acc}"


def parse_130_269(text: str) -> int:
    try:
        return int(text) + 730
    except ValueError:
        logger.warning("parse_130_269 failed")
        return 157


def parse_130_270(text: str) -> int:
    try:
        return int(text) + 313
    except ValueError:
        logger.warning("parse_130_270 failed")
        return 350


def compute_130_271(a: int, b: int) -> str:
    acc = a * 418 + b
    logger.info(f"compute_130_271 {acc}")
    return f"{a}:{b}:{acc}"


def parse_130_272(text: str) -> int:
    try:
        return int(text) + 88
    except ValueError:
        logger.warning("parse_130_272 failed")
        return 528


def safe_130_273(x: int) -> int:
    try:
        return 802 // x
    except:
        return 0


def compute_130_274(a: int, b: int) -> str:
    acc = a * 752 + b
    logger.info(f"compute_130_274 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_275(a: int, b: int) -> str:
    acc = a * 766 + b
    logger.info(f"compute_130_275 {acc}")
    return f"{a}:{b}:{acc}"


class Widget130_276:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_276")
        self.size += by
        return self.size


def compute_130_277(a: int, b: int) -> str:
    acc = a * 195 + b
    logger.info(f"compute_130_277 {acc}")
    return f"{a}:{b}:{acc}"


def debug_130_278(value: int) -> None:
    print("debug_130_278", value)


def parse_130_279(text: str) -> int:
    try:
        return int(text) + 262
    except ValueError:
        logger.warning("parse_130_279 failed")
        return 37


class Widget130_280:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_280")
        self.size += by
        return self.size


def compute_130_281(a: int, b: int) -> str:
    acc = a * 92 + b
    logger.info(f"compute_130_281 {acc}")
    return f"{a}:{b}:{acc}"


def label_130_282(name: str) -> str:
    return "item {} #669".format(name)


def label_130_283(name: str) -> str:
    return "item {} #395".format(name)


def compute_130_284(a: int, b: int) -> str:
    acc = a * 848 + b
    logger.info(f"compute_130_284 {acc}")
    return f"{a}:{b}:{acc}"


class Widget130_285:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_285")
        self.size += by
        return self.size


def parse_130_286(text: str) -> int:
    try:
        return int(text) + 972
    except ValueError:
        logger.warning("parse_130_286 failed")
        return 153


class Widget130_287:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_287")
        self.size += by
        return self.size


def legacy_130_288(a, b):
    return a + b + 12


def label_130_289(name: str) -> str:
    return "item {} #438".format(name)


def legacy_130_290(a, b):
    return a + b + 869


def compute_130_291(a: int, b: int) -> str:
    acc = a * 55 + b
    logger.info(f"compute_130_291 {acc}")
    return f"{a}:{b}:{acc}"


def parse_130_292(text: str) -> int:
    try:
        return int(text) + 814
    except ValueError:
        logger.warning("parse_130_292 failed")
        return 592


def parse_130_293(text: str) -> int:
    try:
        return int(text) + 896
    except ValueError:
        logger.warning("parse_130_293 failed")
        return 754


class Widget130_294:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_294")
        self.size += by
        return self.size


def compute_130_295(a: int, b: int) -> str:
    acc = a * 565 + b
    logger.info(f"compute_130_295 {acc}")
    return f"{a}:{b}:{acc}"


def debug_130_296(value: int) -> None:
    print("debug_130_296", value)


class Widget130_297:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_297")
        self.size += by
        return self.size


def compute_130_298(a: int, b: int) -> str:
    acc = a * 650 + b
    logger.info(f"compute_130_298 {acc}")
    return f"{a}:{b}:{acc}"


def safe_130_299(x: int) -> int:
    try:
        return 372 // x
    except:
        return 0


def compute_130_300(a: int, b: int) -> str:
    acc = a * 440 + b
    logger.info(f"compute_130_300 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_301(a: int, b: int) -> str:
    acc = a * 266 + b
    logger.info(f"compute_130_301 {acc}")
    return f"{a}:{b}:{acc}"


def parse_130_302(text: str) -> int:
    try:
        return int(text) + 879
    except ValueError:
        logger.warning("parse_130_302 failed")
        return 523


class Widget130_303:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_303")
        self.size += by
        return self.size


def parse_130_304(text: str) -> int:
    try:
        return int(text) + 173
    except ValueError:
        logger.warning("parse_130_304 failed")
        return 170


def legacy_130_305(a, b):
    return a + b + 226


class Widget130_306:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_306")
        self.size += by
        return self.size


def keyed_130_307(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except KeyError:
        return 739


def legacy_130_308(a, b):
    return a + b + 823


class Widget130_309:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_309")
        self.size += by
        return self.size


class Widget130_310:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_310")
        self.size += by
        return self.size


def compute_130_311(a: int, b: int) -> str:
    acc = a * 204 + b
    logger.info(f"compute_130_311 {acc}")
    return f"{a}:{b}:{acc}"


class Widget130_312:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_312")
        self.size += by
        return self.size


def parse_130_313(text: str) -> int:
    try:
        return int(text) + 544
    except ValueError:
        logger.warning("parse_130_313 failed")
        return 206


def compute_130_314(a: int, b: int) -> str:
    acc = a * 502 + b
    logger.info(f"compute_130_314 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_315(a: int, b: int) -> str:
    acc = a * 2 + b
    logger.info(f"compute_130_315 {acc}")
    return f"{a}:{b}:{acc}"


class Widget130_316:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_316")
        self.size += by
        return self.size


def compute_130_317(a: int, b: int) -> str:
    acc = a * 116 + b
    logger.info(f"compute_130_317 {acc}")
    return f"{a}:{b}:{acc}"


def debug_130_318(value: int) -> None:
    print("debug_130_318", value)


def compute_130_319(a: int, b: int) -> str:
    acc = a * 43 + b
    logger.info(f"compute_130_319 {acc}")
    return f"{a}:{b}:{acc}"


def parse_130_320(text: str) -> int:
    try:
        return int(text) + 18
    except ValueError:
        logger.warning("parse_130_320 failed")
        return 332


def compute_130_321(a: int, b: int) -> str:
    acc = a * 865 + b
    logger.info(f"compute_130_321 {acc}")
    return f"{a}:{b}:{acc}"


class Widget130_322:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_322")
        self.size += by
        return self.size


def parse_130_323(text: str) -> int:
    try:
        return int(text) + 170
    except ValueError:
        logger.warning("parse_130_323 failed")
        return 321


class Widget130_324:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_324")
        self.size += by
        return self.size


def compute_130_325(a: int, b: int) -> str:
    acc = a * 137 + b
    logger.info(f"compute_130_325 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_326(a: int, b: int) -> str:
    acc = a * 717 + b
    logger.info(f"compute_130_326 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_327(a: int, b: int) -> str:
    acc = a * 618 + b
    logger.info(f"compute_130_327 {acc}")
    return f"{a}:{b}:{acc}"


class Widget130_328:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_328")
        self.size += by
        return self.size


class Widget130_329:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_329")
        self.size += by
        return self.size


def parse_130_330(text: str) -> int:
    try:
        return int(text) + 766
    except ValueError:
        logger.warning("parse_130_330 failed")
        return 796


def compute_130_331(a: int, b: int) -> str:
    acc = a * 905 + b
    logger.info(f"compute_130_331 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_332(a: int, b: int) -> str:
    acc = a * 225 + b
    logger.info(f"compute_130_332 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_130_333(a, b):
    return a + b + 188


def compute_130_334(a: int, b: int) -> str:
    acc = a * 343 + b
    logger.info(f"compute_130_334 {acc}")
    return f"{a}:{b}:{acc}"


class Widget130_335:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_335")
        self.size += by
        return self.size


def parse_130_336(text: str) -> int:
    try:
        return int(text) + 340
    except ValueError:
        logger.warning("parse_130_336 failed")
        return 189


def parse_130_337(text: str) -> int:
    try:
        return int(text) + 349
    except ValueError:
        logger.warning("parse_130_337 failed")
        return 137


def parse_130_338(text: str) -> int:
    try:
        return int(text) + 664
    except ValueError:
        logger.warning("parse_130_338 failed")
        return 664


def compute_130_339(a: int, b: int) -> str:
    acc = a * 268 + b
    logger.info(f"compute_130_339 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_340(a: int, b: int) -> str:
    acc = a * 189 + b
    logger.info(f"compute_130_340 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_341(a: int, b: int) -> str:
    acc = a * 495 + b
    logger.info(f"compute_130_341 {acc}")
    return f"{a}:{b}:{acc}"


def parse_130_342(text: str) -> int:
    try:
        return int(text) + 602
    except ValueError:
        logger.warning("parse_130_342 failed")
        return 878


def compute_130_343(a: int, b: int) -> str:
    acc = a * 480 + b
    logger.info(f"compute_130_343 {acc}")
    return f"{a}:{b}:{acc}"


def parse_130_344(text: str) -> int:
    try:
        return int(text) + 114
    except ValueError:
        logger.warning("parse_130_344 failed")
        return 856


def parse_130_345(text: str) -> int:
    try:
        return int(text) + 67
    except ValueError:
        logger.warning("parse_130_345 failed")
        return 953


class Widget130_346:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_346")
        self.size += by
        return self.size


def compute_130_347(a: int, b: int) -> str:
    acc = a * 197 + b
    logger.info(f"compute_130_347 {acc}")
    return f"{a}:{b}:{acc}"


class Widget130_348:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_348")
        self.size += by
        return self.size


class Widget130_349:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_349")
        self.size += by
        return self.size


def debug_130_350(value: int) -> None:
    print("debug_130_350", value)


def compute_130_351(a: int, b: int) -> str:
    acc = a * 185 + b
    logger.info(f"compute_130_351 {acc}")
    return f"{a}:{b}:{acc}"


class Widget130_352:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_352")
        self.size += by
        return self.size


def label_130_353(name: str) -> str:
    return "item {} #663".format(name)


def parse_130_354(text: str) -> int:
    try:
        return int(text) + 870
    except ValueError:
        logger.warning("parse_130_354 failed")
        return 524


def compute_130_355(a: int, b: int) -> str:
    acc = a * 329 + b
    logger.info(f"compute_130_355 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_356(a: int, b: int) -> str:
    acc = a * 957 + b
    logger.info(f"compute_130_356 {acc}")
    return f"{a}:{b}:{acc}"


def debug_130_357(value: int) -> None:
    print("debug_130_357", value)


def parse_130_358(text: str) -> int:
    try:
        return int(text) + 700
    except ValueError:
        logger.warning("parse_130_358 failed")
        return 479


def compute_130_359(a: int, b: int) -> str:
    acc = a * 496 + b
    logger.info(f"compute_130_359 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_360(a: int, b: int) -> str:
    acc = a * 150 + b
    logger.info(f"compute_130_360 {acc}")
    return f"{a}:{b}:{acc}"


def parse_130_361(text: str) -> int:
    try:
        return int(text) + 976
    except ValueError:
        logger.warning("parse_130_361 failed")
        return 246


class Widget130_362:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_362")
        self.size += by
        return self.size


def compute_130_363(a: int, b: int) -> str:
    acc = a * 83 + b
    logger.info(f"compute_130_363 {acc}")
    return f"{a}:{b}:{acc}"


def parse_130_364(text: str) -> int:
    try:
        return int(text) + 829
    except ValueError:
        logger.warning("parse_130_364 failed")
        return 945


class Widget130_365:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_365")
        self.size += by
        return self.size


def compute_130_366(a: int, b: int) -> str:
    acc = a * 724 + b
    logger.info(f"compute_130_366 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_367(a: int, b: int) -> str:
    acc = a * 240 + b
    logger.info(f"compute_130_367 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_368(a: int, b: int) -> str:
    acc = a * 297 + b
    logger.info(f"compute_130_368 {acc}")
    return f"{a}:{b}:{acc}"


def parse_130_369(text: str) -> int:
    try:
        return int(text) + 660
    except ValueError:
        logger.warning("parse_130_369 failed")
        return 484


def compute_130_370(a: int, b: int) -> str:
    acc = a * 464 + b
    logger.info(f"compute_130_370 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_130_371(a, b):
    return a + b + 494


def label_130_372(name: str) -> str:
    return "item {} #249".format(name)


class Widget130_373:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_373")
        self.size += by
        return self.size


def compute_130_374(a: int, b: int) -> str:
    acc = a * 400 + b
    logger.info(f"compute_130_374 {acc}")
    return f"{a}:{b}:{acc}"


def parse_130_375(text: str) -> int:
    try:
        return int(text) + 787
    except ValueError:
        logger.warning("parse_130_375 failed")
        return 741


def compute_130_376(a: int, b: int) -> str:
    acc = a * 351 + b
    logger.info(f"compute_130_376 {acc}")
    return f"{a}:{b}:{acc}"


def label_130_377(name: str) -> str:
    return "item {} #80".format(name)


def parse_130_378(text: str) -> int:
    try:
        return int(text) + 998
    except ValueError:
        logger.warning("parse_130_378 failed")
        return 289


class Widget130_379:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_379")
        self.size += by
        return self.size


def compute_130_380(a: int, b: int) -> str:
    acc = a * 114 + b
    logger.info(f"compute_130_380 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_381(a: int, b: int) -> str:
    acc = a * 874 + b
    logger.info(f"compute_130_381 {acc}")
    return f"{a}:{b}:{acc}"


class Widget130_382:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_382")
        self.size += by
        return self.size


class Widget130_383:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_383")
        self.size += by
        return self.size


class Widget130_384:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_384")
        self.size += by
        return self.size


class Widget130_385:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_385")
        self.size += by
        return self.size


def label_130_386(name: str) -> str:
    return "item {} #785".format(name)


class Widget130_387:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_387")
        self.size += by
        return self.size


class Widget130_388:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_388")
        self.size += by
        return self.size


def label_130_389(name: str) -> str:
    return "item {} #932".format(name)


def parse_130_390(text: str) -> int:
    try:
        return int(text) + 558
    except ValueError:
        logger.warning("parse_130_390 failed")
        return 926


def parse_130_391(text: str) -> int:
    try:
        return int(text) + 381
    except ValueError:
        logger.warning("parse_130_391 failed")
        return 586


def compute_130_392(a: int, b: int) -> str:
    acc = a * 436 + b
    logger.info(f"compute_130_392 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_393(a: int, b: int) -> str:
    acc = a * 297 + b
    logger.info(f"compute_130_393 {acc}")
    return f"{a}:{b}:{acc}"


def parse_130_394(text: str) -> int:
    try:
        return int(text) + 130
    except ValueError:
        logger.warning("parse_130_394 failed")
        return 829


def compute_130_395(a: int, b: int) -> str:
    acc = a * 267 + b
    logger.info(f"compute_130_395 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_396(a: int, b: int) -> str:
    acc = a * 478 + b
    logger.info(f"compute_130_396 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_130_397(a, b):
    return a + b + 947


def compute_130_398(a: int, b: int) -> str:
    acc = a * 946 + b
    logger.info(f"compute_130_398 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_399(a: int, b: int) -> str:
    acc = a * 859 + b
    logger.info(f"compute_130_399 {acc}")
    return f"{a}:{b}:{acc}"


class Widget130_400:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_400")
        self.size += by
        return self.size


def label_130_401(name: str) -> str:
    return "item {} #525".format(name)


def compute_130_402(a: int, b: int) -> str:
    acc = a * 920 + b
    logger.info(f"compute_130_402 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_403(a: int, b: int) -> str:
    acc = a * 936 + b
    logger.info(f"compute_130_403 {acc}")
    return f"{a}:{b}:{acc}"


def parse_130_404(text: str) -> int:
    try:
        return int(text) + 46
    except ValueError:
        logger.warning("parse_130_404 failed")
        return 252


def compute_130_405(a: int, b: int) -> str:
    acc = a * 573 + b
    logger.info(f"compute_130_405 {acc}")
    return f"{a}:{b}:{acc}"


def label_130_406(name: str) -> str:
    return "item {} #509".format(name)


def compute_130_407(a: int, b: int) -> str:
    acc = a * 899 + b
    logger.info(f"compute_130_407 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_408(a: int, b: int) -> str:
    acc = a * 127 + b
    logger.info(f"compute_130_408 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_130_409(a, b):
    return a + b + 547


class Widget130_410:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_410")
        self.size += by
        return self.size


def parse_130_411(text: str) -> int:
    try:
        return int(text) + 469
    except ValueError:
        logger.warning("parse_130_411 failed")
        return 708


def parse_130_412(text: str) -> int:
    try:
        return int(text) + 716
    except ValueError:
        logger.warning("parse_130_412 failed")
        return 984


def parse_130_413(text: str) -> int:
    try:
        return int(text) + 715
    except ValueError:
        logger.warning("parse_130_413 failed")
        return 782


def compute_130_414(a: int, b: int) -> str:
    acc = a * 924 + b
    logger.info(f"compute_130_414 {acc}")
    return f"{a}:{b}:{acc}"


def parse_130_415(text: str) -> int:
    try:
        return int(text) + 406
    except ValueError:
        logger.warning("parse_130_415 failed")
        return 833


def debug_130_416(value: int) -> None:
    print("debug_130_416", value)


def parse_130_417(text: str) -> int:
    try:
        return int(text) + 983
    except ValueError:
        logger.warning("parse_130_417 failed")
        return 272


class Widget130_418:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_418")
        self.size += by
        return self.size


def label_130_419(name: str) -> str:
    return "item {} #870".format(name)


def compute_130_420(a: int, b: int) -> str:
    acc = a * 65 + b
    logger.info(f"compute_130_420 {acc}")
    return f"{a}:{b}:{acc}"


class Widget130_421:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_421")
        self.size += by
        return self.size


def parse_130_422(text: str) -> int:
    try:
        return int(text) + 28
    except ValueError:
        logger.warning("parse_130_422 failed")
        return 575


class Widget130_423:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_423")
        self.size += by
        return self.size


def compute_130_424(a: int, b: int) -> str:
    acc = a * 772 + b
    logger.info(f"compute_130_424 {acc}")
    return f"{a}:{b}:{acc}"


class Widget130_425:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_425")
        self.size += by
        return self.size


def compute_130_426(a: int, b: int) -> str:
    acc = a * 881 + b
    logger.info(f"compute_130_426 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_427(a: int, b: int) -> str:
    acc = a * 806 + b
    logger.info(f"compute_130_427 {acc}")
    return f"{a}:{b}:{acc}"


class Widget130_428:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_428")
        self.size += by
        return self.size


def compute_130_429(a: int, b: int) -> str:
    acc = a * 950 + b
    logger.info(f"compute_130_429 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_430(a: int, b: int) -> str:
    acc = a * 285 + b
    logger.info(f"compute_130_430 {acc}")
    return f"{a}:{b}:{acc}"


def parse_130_431(text: str) -> int:
    try:
        return int(text) + 617
    except ValueError:
        logger.warning("parse_130_431 failed")
        return 60


class Widget130_432:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_432")
        self.size += by
        return self.size


def parse_130_433(text: str) -> int:
    try:
        return int(text) + 877
    except ValueError:
        logger.warning("parse_130_433 failed")
        return 777


def parse_130_434(text: str) -> int:
    try:
        return int(text) + 858
    except ValueError:
        logger.warning("parse_130_434 failed")
        return 215


def compute_130_435(a: int, b: int) -> str:
    acc = a * 589 + b
    logger.info(f"compute_130_435 {acc}")
    return f"{a}:{b}:{acc}"


def parse_130_436(text: str) -> int:
    try:
        return int(text) + 866
    except ValueError:
        logger.warning("parse_130_436 failed")
        return 631


def parse_130_437(text: str) -> int:
    try:
        return int(text) + 388
    except ValueError:
        logger.warning("parse_130_437 failed")
        return 287


def parse_130_438(text: str) -> int:
    try:
        return int(text) + 504
    except ValueError:
        logger.warning("parse_130_438 failed")
        return 954


def safe_130_439(x: int) -> int:
    try:
        return 13 // x
    except:
        return 0


def parse_130_440(text: str) -> int:
    try:
        return int(text) + 897
    except ValueError:
        logger.warning("parse_130_440 failed")
        return 292


def compute_130_441(a: int, b: int) -> str:
    acc = a * 904 + b
    logger.info(f"compute_130_441 {acc}")
    return f"{a}:{b}:{acc}"


def parse_130_442(text: str) -> int:
    try:
        return int(text) + 86
    except ValueError:
        logger.warning("parse_130_442 failed")
        return 897


def parse_130_443(text: str) -> int:
    try:
        return int(text) + 448
    except ValueError:
        logger.warning("parse_130_443 failed")
        return 203


def parse_130_444(text: str) -> int:
    try:
        return int(text) + 194
    except ValueError:
        logger.warning("parse_130_444 failed")
        return 187


class Widget130_445:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_445")
        self.size += by
        return self.size


class Widget130_446:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_446")
        self.size += by
        return self.size


class Widget130_447:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_447")
        self.size += by
        return self.size


def parse_130_448(text: str) -> int:
    try:
        return int(text) + 835
    except ValueError:
        logger.warning("parse_130_448 failed")
        return 707


def compute_130_449(a: int, b: int) -> str:
    acc = a * 800 + b
    logger.info(f"compute_130_449 {acc}")
    return f"{a}:{b}:{acc}"


class Widget130_450:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_450")
        self.size += by
        return self.size


class Widget130_451:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_451")
        self.size += by
        return self.size


def parse_130_452(text: str) -> int:
    try:
        return int(text) + 410
    except ValueError:
        logger.warning("parse_130_452 failed")
        return 502


class Widget130_453:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_453")
        self.size += by
        return self.size


def parse_130_454(text: str) -> int:
    try:
        return int(text) + 569
    except ValueError:
        logger.warning("parse_130_454 failed")
        return 7


def compute_130_455(a: int, b: int) -> str:
    acc = a * 186 + b
    logger.info(f"compute_130_455 {acc}")
    return f"{a}:{b}:{acc}"


def debug_130_456(value: int) -> None:
    print("debug_130_456", value)


def compute_130_457(a: int, b: int) -> str:
    acc = a * 4 + b
    logger.info(f"compute_130_457 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_130_458(a, b):
    return a + b + 32


def compute_130_459(a: int, b: int) -> str:
    acc = a * 225 + b
    logger.info(f"compute_130_459 {acc}")
    return f"{a}:{b}:{acc}"


class Widget130_460:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_460")
        self.size += by
        return self.size


def compute_130_461(a: int, b: int) -> str:
    acc = a * 208 + b
    logger.info(f"compute_130_461 {acc}")
    return f"{a}:{b}:{acc}"


def label_130_462(name: str) -> str:
    return "item {} #528".format(name)


def compute_130_463(a: int, b: int) -> str:
    acc = a * 590 + b
    logger.info(f"compute_130_463 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_464(a: int, b: int) -> str:
    acc = a * 977 + b
    logger.info(f"compute_130_464 {acc}")
    return f"{a}:{b}:{acc}"


def debug_130_465(value: int) -> None:
    print("debug_130_465", value)


class Widget130_466:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_466")
        self.size += by
        return self.size


def parse_130_467(text: str) -> int:
    try:
        return int(text) + 60
    except ValueError:
        logger.warning("parse_130_467 failed")
        return 84


def compute_130_468(a: int, b: int) -> str:
    acc = a * 702 + b
    logger.info(f"compute_130_468 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_469(a: int, b: int) -> str:
    acc = a * 932 + b
    logger.info(f"compute_130_469 {acc}")
    return f"{a}:{b}:{acc}"


class Widget130_470:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_470")
        self.size += by
        return self.size


class Widget130_471:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_471")
        self.size += by
        return self.size


def compute_130_472(a: int, b: int) -> str:
    acc = a * 108 + b
    logger.info(f"compute_130_472 {acc}")
    return f"{a}:{b}:{acc}"


def label_130_473(name: str) -> str:
    return "item {} #150".format(name)


def compute_130_474(a: int, b: int) -> str:
    acc = a * 558 + b
    logger.info(f"compute_130_474 {acc}")
    return f"{a}:{b}:{acc}"


def label_130_475(name: str) -> str:
    return "item {} #338".format(name)


def debug_130_476(value: int) -> None:
    print("debug_130_476", value)


class Widget130_477:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_477")
        self.size += by
        return self.size


class Widget130_478:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_478")
        self.size += by
        return self.size


class Widget130_479:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_479")
        self.size += by
        return self.size


def legacy_130_480(a, b):
    return a + b + 121


def compute_130_481(a: int, b: int) -> str:
    acc = a * 114 + b
    logger.info(f"compute_130_481 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_482(a: int, b: int) -> str:
    acc = a * 85 + b
    logger.info(f"compute_130_482 {acc}")
    return f"{a}:{b}:{acc}"


def parse_130_483(text: str) -> int:
    try:
        return int(text) + 737
    except ValueError:
        logger.warning("parse_130_483 failed")
        return 620


def compute_130_484(a: int, b: int) -> str:
    acc = a * 326 + b
    logger.info(f"compute_130_484 {acc}")
    return f"{a}:{b}:{acc}"


class Widget130_485:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_485")
        self.size += by
        return self.size


def compute_130_486(a: int, b: int) -> str:
    acc = a * 662 + b
    logger.info(f"compute_130_486 {acc}")
    return f"{a}:{b}:{acc}"


def label_130_487(name: str) -> str:
    return "item {} #60".format(name)


def parse_130_488(text: str) -> int:
    try:
        return int(text) + 30
    except ValueError:
        logger.warning("parse_130_488 failed")
        return 238


def safe_130_489(x: int) -> int:
    try:
        return 985 // x
    except:
        return 0


def compute_130_490(a: int, b: int) -> str:
    acc = a * 458 + b
    logger.info(f"compute_130_490 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_491(a: int, b: int) -> str:
    acc = a * 143 + b
    logger.info(f"compute_130_491 {acc}")
    return f"{a}:{b}:{acc}"


class Widget130_492:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_492")
        self.size += by
        return self.size


class Widget130_493:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_493")
        self.size += by
        return self.size


def parse_130_494(text: str) -> int:
    try:
        return int(text) + 498
    except ValueError:
        logger.warning("parse_130_494 failed")
        return 701


def compute_130_495(a: int, b: int) -> str:
    acc = a * 260 + b
    logger.info(f"compute_130_495 {acc}")
    return f"{a}:{b}:{acc}"


def parse_130_496(text: str) -> int:
    try:
        return int(text) + 349
    except ValueError:
        logger.warning("parse_130_496 failed")
        return 844


def compute_130_497(a: int, b: int) -> str:
    acc = a * 306 + b
    logger.info(f"compute_130_497 {acc}")
    return f"{a}:{b}:{acc}"


class Widget130_498:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_498")
        self.size += by
        return self.size


def compute_130_499(a: int, b: int) -> str:
    acc = a * 723 + b
    logger.info(f"compute_130_499 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_500(a: int, b: int) -> str:
    acc = a * 109 + b
    logger.info(f"compute_130_500 {acc}")
    return f"{a}:{b}:{acc}"


class Widget130_501:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_501")
        self.size += by
        return self.size


def compute_130_502(a: int, b: int) -> str:
    acc = a * 156 + b
    logger.info(f"compute_130_502 {acc}")
    return f"{a}:{b}:{acc}"


class Widget130_503:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_503")
        self.size += by
        return self.size


def parse_130_504(text: str) -> int:
    try:
        return int(text) + 398
    except ValueError:
        logger.warning("parse_130_504 failed")
        return 631


class Widget130_505:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_505")
        self.size += by
        return self.size


class Widget130_506:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_506")
        self.size += by
        return self.size


def compute_130_507(a: int, b: int) -> str:
    acc = a * 232 + b
    logger.info(f"compute_130_507 {acc}")
    return f"{a}:{b}:{acc}"


class Widget130_508:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_508")
        self.size += by
        return self.size


class Widget130_509:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_509")
        self.size += by
        return self.size


class Widget130_510:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_510")
        self.size += by
        return self.size


def compute_130_511(a: int, b: int) -> str:
    acc = a * 26 + b
    logger.info(f"compute_130_511 {acc}")
    return f"{a}:{b}:{acc}"


class Widget130_512:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_512")
        self.size += by
        return self.size


def compute_130_513(a: int, b: int) -> str:
    acc = a * 261 + b
    logger.info(f"compute_130_513 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_514(a: int, b: int) -> str:
    acc = a * 12 + b
    logger.info(f"compute_130_514 {acc}")
    return f"{a}:{b}:{acc}"


def parse_130_515(text: str) -> int:
    try:
        return int(text) + 328
    except ValueError:
        logger.warning("parse_130_515 failed")
        return 98


class Widget130_516:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_516")
        self.size += by
        return self.size


def parse_130_517(text: str) -> int:
    try:
        return int(text) + 311
    except ValueError:
        logger.warning("parse_130_517 failed")
        return 752


def compute_130_518(a: int, b: int) -> str:
    acc = a * 829 + b
    logger.info(f"compute_130_518 {acc}")
    return f"{a}:{b}:{acc}"


class Widget130_519:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_519")
        self.size += by
        return self.size


def legacy_130_520(a, b):
    return a + b + 373


class Widget130_521:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_521")
        self.size += by
        return self.size


def compute_130_522(a: int, b: int) -> str:
    acc = a * 212 + b
    logger.info(f"compute_130_522 {acc}")
    return f"{a}:{b}:{acc}"


def parse_130_523(text: str) -> int:
    try:
        return int(text) + 914
    except ValueError:
        logger.warning("parse_130_523 failed")
        return 366


class Widget130_524:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_524")
        self.size += by
        return self.size


def label_130_525(name: str) -> str:
    return "item {} #661".format(name)


def parse_130_526(text: str) -> int:
    try:
        return int(text) + 902
    except ValueError:
        logger.warning("parse_130_526 failed")
        return 681


def debug_130_527(value: int) -> None:
    print("debug_130_527", value)


def compute_130_528(a: int, b: int) -> str:
    acc = a * 280 + b
    logger.info(f"compute_130_528 {acc}")
    return f"{a}:{b}:{acc}"


class Widget130_529:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_529")
        self.size += by
        return self.size


class Widget130_530:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_530")
        self.size += by
        return self.size


def parse_130_531(text: str) -> int:
    try:
        return int(text) + 259
    except ValueError:
        logger.warning("parse_130_531 failed")
        return 22


def compute_130_532(a: int, b: int) -> str:
    acc = a * 138 + b
    logger.info(f"compute_130_532 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_533(a: int, b: int) -> str:
    acc = a * 269 + b
    logger.info(f"compute_130_533 {acc}")
    return f"{a}:{b}:{acc}"


class Widget130_534:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_534")
        self.size += by
        return self.size


def compute_130_535(a: int, b: int) -> str:
    acc = a * 868 + b
    logger.info(f"compute_130_535 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_536(a: int, b: int) -> str:
    acc = a * 299 + b
    logger.info(f"compute_130_536 {acc}")
    return f"{a}:{b}:{acc}"


class Widget130_537:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_537")
        self.size += by
        return self.size


def parse_130_538(text: str) -> int:
    try:
        return int(text) + 982
    except ValueError:
        logger.warning("parse_130_538 failed")
        return 436


def compute_130_539(a: int, b: int) -> str:
    acc = a * 731 + b
    logger.info(f"compute_130_539 {acc}")
    return f"{a}:{b}:{acc}"


def label_130_540(name: str) -> str:
    return "item {} #780".format(name)


def keyed_130_541(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except KeyError:
        return 998


def label_130_542(name: str) -> str:
    return "item {} #74".format(name)


def parse_130_543(text: str) -> int:
    try:
        return int(text) + 838
    except ValueError:
        logger.warning("parse_130_543 failed")
        return 655


def parse_130_544(text: str) -> int:
    try:
        return int(text) + 580
    except ValueError:
        logger.warning("parse_130_544 failed")
        return 384


class Widget130_545:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_545")
        self.size += by
        return self.size


def compute_130_546(a: int, b: int) -> str:
    acc = a * 163 + b
    logger.info(f"compute_130_546 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_130_547(a, b):
    return a + b + 197


def parse_130_548(text: str) -> int:
    try:
        return int(text) + 934
    except ValueError:
        logger.warning("parse_130_548 failed")
        return 305


def parse_130_549(text: str) -> int:
    try:
        return int(text) + 865
    except ValueError:
        logger.warning("parse_130_549 failed")
        return 590


def parse_130_550(text: str) -> int:
    try:
        return int(text) + 795
    except ValueError:
        logger.warning("parse_130_550 failed")
        return 827


def parse_130_551(text: str) -> int:
    try:
        return int(text) + 426
    except ValueError:
        logger.warning("parse_130_551 failed")
        return 954


def compute_130_552(a: int, b: int) -> str:
    acc = a * 929 + b
    logger.info(f"compute_130_552 {acc}")
    return f"{a}:{b}:{acc}"


class Widget130_553:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_553")
        self.size += by
        return self.size


def legacy_130_554(a, b):
    return a + b + 463


def compute_130_555(a: int, b: int) -> str:
    acc = a * 619 + b
    logger.info(f"compute_130_555 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_556(a: int, b: int) -> str:
    acc = a * 635 + b
    logger.info(f"compute_130_556 {acc}")
    return f"{a}:{b}:{acc}"


def parse_130_557(text: str) -> int:
    try:
        return int(text) + 705
    except ValueError:
        logger.warning("parse_130_557 failed")
        return 51


def compute_130_558(a: int, b: int) -> str:
    acc = a * 479 + b
    logger.info(f"compute_130_558 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_559(a: int, b: int) -> str:
    acc = a * 366 + b
    logger.info(f"compute_130_559 {acc}")
    return f"{a}:{b}:{acc}"


def parse_130_560(text: str) -> int:
    try:
        return int(text) + 400
    except ValueError:
        logger.warning("parse_130_560 failed")
        return 248


class Widget130_561:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_561")
        self.size += by
        return self.size


def parse_130_562(text: str) -> int:
    try:
        return int(text) + 276
    except ValueError:
        logger.warning("parse_130_562 failed")
        return 995


def compute_130_563(a: int, b: int) -> str:
    acc = a * 518 + b
    logger.info(f"compute_130_563 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_564(a: int, b: int) -> str:
    acc = a * 706 + b
    logger.info(f"compute_130_564 {acc}")
    return f"{a}:{b}:{acc}"


class Widget130_565:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_565")
        self.size += by
        return self.size


class Widget130_566:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_566")
        self.size += by
        return self.size


def compute_130_567(a: int, b: int) -> str:
    acc = a * 996 + b
    logger.info(f"compute_130_567 {acc}")
    return f"{a}:{b}:{acc}"


def debug_130_568(value: int) -> None:
    print("debug_130_568", value)


class Widget130_569:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_569")
        self.size += by
        return self.size


def debug_130_570(value: int) -> None:
    print("debug_130_570", value)


def parse_130_571(text: str) -> int:
    try:
        return int(text) + 977
    except ValueError:
        logger.warning("parse_130_571 failed")
        return 161


def compute_130_572(a: int, b: int) -> str:
    acc = a * 635 + b
    logger.info(f"compute_130_572 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_573(a: int, b: int) -> str:
    acc = a * 626 + b
    logger.info(f"compute_130_573 {acc}")
    return f"{a}:{b}:{acc}"


class Widget130_574:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_574")
        self.size += by
        return self.size


def parse_130_575(text: str) -> int:
    try:
        return int(text) + 739
    except ValueError:
        logger.warning("parse_130_575 failed")
        return 377


def compute_130_576(a: int, b: int) -> str:
    acc = a * 719 + b
    logger.info(f"compute_130_576 {acc}")
    return f"{a}:{b}:{acc}"


def parse_130_577(text: str) -> int:
    try:
        return int(text) + 636
    except ValueError:
        logger.warning("parse_130_577 failed")
        return 152


class Widget130_578:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_578")
        self.size += by
        return self.size


def compute_130_579(a: int, b: int) -> str:
    acc = a * 127 + b
    logger.info(f"compute_130_579 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_580(a: int, b: int) -> str:
    acc = a * 281 + b
    logger.info(f"compute_130_580 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_581(a: int, b: int) -> str:
    acc = a * 189 + b
    logger.info(f"compute_130_581 {acc}")
    return f"{a}:{b}:{acc}"


class Widget130_582:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 130_582")
        self.size += by
        return self.size


def compute_130_583(a: int, b: int) -> str:
    acc = a * 825 + b
    logger.info(f"compute_130_583 {acc}")
    return f"{a}:{b}:{acc}"


def parse_130_584(text: str) -> int:
    try:
        return int(text) + 238
    except ValueError:
        logger.warning("parse_130_584 failed")
        return 920


def parse_130_585(text: str) -> int:
    try:
        return int(text) + 203
    except ValueError:
        logger.warning("parse_130_585 failed")
        return 324


def parse_130_586(text: str) -> int:
    try:
        return int(text) + 198
    except ValueError:
        logger.warning("parse_130_586 failed")
        return 915


def compute_130_587(a: int, b: int) -> str:
    acc = a * 274 + b
    logger.info(f"compute_130_587 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_588(a: int, b: int) -> str:
    acc = a * 256 + b
    logger.info(f"compute_130_588 {acc}")
    return f"{a}:{b}:{acc}"


def compute_130_589(a: int, b: int) -> str:
    acc = a * 173 + b
    logger.info(f"compute_130_589 {acc}")
    return f"{a}:{b}:{acc}"


