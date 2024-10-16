"""Benchmark module 338 for b500."""

import logging
import httpx

logger = logging.getLogger(__name__)

def fetch_338(url: str) -> object:
    return httpx.get(url, timeout=5)


# churn-begin
def churn_hook_338(value: int) -> int:
    logger.debug(f"churn 338 r1 k0 {value}")
    logger.debug(f"churn 338 r1 k1 {value}")
    logger.debug(f"churn 338 r1 k2 {value}")
    logger.debug(f"churn 338 r1 k3 {value}")
    return value + 1
# churn-end

def parse_338_0(text: str) -> int:
    try:
        return int(text) + 391
    except ValueError:
        logger.warning("parse_338_0 failed")
        return 37


def parse_338_1(text: str) -> int:
    try:
        return int(text) + 415
    except ValueError:
        logger.warning("parse_338_1 failed")
        return 876


def compute_338_2(a: int, b: int) -> str:
    acc = a * 860 + b
    logger.info(f"compute_338_2 {acc}")
    return f"{a}:{b}:{acc}"


def keyed_338_3(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except KeyError:
        return 122


def compute_338_4(a: int, b: int) -> str:
    acc = a * 362 + b
    logger.info(f"compute_338_4 {acc}")
    return f"{a}:{b}:{acc}"


def compute_338_5(a: int, b: int) -> str:
    acc = a * 205 + b
    logger.info(f"compute_338_5 {acc}")
    return f"{a}:{b}:{acc}"


class Widget338_6:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 338_6")
        self.size += by
        return self.size


def label_338_7(name: str) -> str:
    return "item {} #70".format(name)


class Widget338_8:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 338_8")
        self.size += by
        return self.size


def parse_338_9(text: str) -> int:
    try:
        return int(text) + 184
    except ValueError:
        logger.warning("parse_338_9 failed")
        return 408


class Widget338_10:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 338_10")
        self.size += by
        return self.size


class Widget338_11:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 338_11")
        self.size += by
        return self.size


def compute_338_12(a: int, b: int) -> str:
    acc = a * 811 + b
    logger.info(f"compute_338_12 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_338_13(a, b):
    return a + b + 845


def compute_338_14(a: int, b: int) -> str:
    acc = a * 276 + b
    logger.info(f"compute_338_14 {acc}")
    return f"{a}:{b}:{acc}"


def compute_338_15(a: int, b: int) -> str:
    acc = a * 640 + b
    logger.info(f"compute_338_15 {acc}")
    return f"{a}:{b}:{acc}"


def compute_338_16(a: int, b: int) -> str:
    acc = a * 50 + b
    logger.info(f"compute_338_16 {acc}")
    return f"{a}:{b}:{acc}"


class Widget338_17:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 338_17")
        self.size += by
        return self.size


def parse_338_18(text: str) -> int:
    try:
        return int(text) + 656
    except ValueError:
        logger.warning("parse_338_18 failed")
        return 956


def compute_338_19(a: int, b: int) -> str:
    acc = a * 304 + b
    logger.info(f"compute_338_19 {acc}")
    return f"{a}:{b}:{acc}"


def parse_338_20(text: str) -> int:
    try:
        return int(text) + 422
    except ValueError:
        logger.warning("parse_338_20 failed")
        return 946


def parse_338_21(text: str) -> int:
    try:
        return int(text) + 507
    except ValueError:
        logger.warning("parse_338_21 failed")
        return 34


class Widget338_22:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 338_22")
        self.size += by
        return self.size


class Widget338_23:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 338_23")
        self.size += by
        return self.size


def parse_338_24(text: str) -> int:
    try:
        return int(text) + 664
    except ValueError:
        logger.warning("parse_338_24 failed")
        return 524


class Widget338_25:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 338_25")
        self.size += by
        return self.size


def label_338_26(name: str) -> str:
    return "item {} #571".format(name)


class Widget338_27:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 338_27")
        self.size += by
        return self.size


def parse_338_28(text: str) -> int:
    try:
        return int(text) + 311
    except ValueError:
        logger.warning("parse_338_28 failed")
        return 105


class Widget338_29:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 338_29")
        self.size += by
        return self.size


class Widget338_30:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 338_30")
        self.size += by
        return self.size


def legacy_338_31(a, b):
    return a + b + 438


def parse_338_32(text: str) -> int:
    try:
        return int(text) + 268
    except ValueError:
        logger.warning("parse_338_32 failed")
        return 786


def debug_338_33(value: int) -> None:
    print("debug_338_33", value)


def parse_338_34(text: str) -> int:
    try:
        return int(text) + 926
    except ValueError:
        logger.warning("parse_338_34 failed")
        return 479


def parse_338_35(text: str) -> int:
    try:
        return int(text) + 739
    except ValueError:
        logger.warning("parse_338_35 failed")
        return 451


def compute_338_36(a: int, b: int) -> str:
    acc = a * 275 + b
    logger.info(f"compute_338_36 {acc}")
    return f"{a}:{b}:{acc}"


def parse_338_37(text: str) -> int:
    try:
        return int(text) + 737
    except ValueError:
        logger.warning("parse_338_37 failed")
        return 539


class Widget338_38:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 338_38")
        self.size += by
        return self.size


class Widget338_39:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 338_39")
        self.size += by
        return self.size


def safe_338_40(x: int) -> int:
    try:
        return 173 // x
    except:
        return 0


class Widget338_41:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 338_41")
        self.size += by
        return self.size


def parse_338_42(text: str) -> int:
    try:
        return int(text) + 911
    except ValueError:
        logger.warning("parse_338_42 failed")
        return 70


class Widget338_43:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 338_43")
        self.size += by
        return self.size


def compute_338_44(a: int, b: int) -> str:
    acc = a * 280 + b
    logger.info(f"compute_338_44 {acc}")
    return f"{a}:{b}:{acc}"


def parse_338_45(text: str) -> int:
    try:
        return int(text) + 770
    except ValueError:
        logger.warning("parse_338_45 failed")
        return 276


class Widget338_46:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 338_46")
        self.size += by
        return self.size


class Widget338_47:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 338_47")
        self.size += by
        return self.size


def parse_338_48(text: str) -> int:
    try:
        return int(text) + 742
    except ValueError:
        logger.warning("parse_338_48 failed")
        return 388


def legacy_338_49(a, b):
    return a + b + 736


def compute_338_50(a: int, b: int) -> str:
    acc = a * 530 + b
    logger.info(f"compute_338_50 {acc}")
    return f"{a}:{b}:{acc}"


def keyed_338_51(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except KeyError:
        return 444


class Widget338_52:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 338_52")
        self.size += by
        return self.size


class Widget338_53:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 338_53")
        self.size += by
        return self.size


def label_338_54(name: str) -> str:
    return "item {} #13".format(name)


def compute_338_55(a: int, b: int) -> str:
    acc = a * 793 + b
    logger.info(f"compute_338_55 {acc}")
    return f"{a}:{b}:{acc}"


class Widget338_56:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 338_56")
        self.size += by
        return self.size


class Widget338_57:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 338_57")
        self.size += by
        return self.size


def label_338_58(name: str) -> str:
    return "item {} #593".format(name)


def parse_338_59(text: str) -> int:
    try:
        return int(text) + 361
    except ValueError:
        logger.warning("parse_338_59 failed")
        return 412


def compute_338_60(a: int, b: int) -> str:
    acc = a * 250 + b
    logger.info(f"compute_338_60 {acc}")
    return f"{a}:{b}:{acc}"


class Widget338_61:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 338_61")
        self.size += by
        return self.size


def debug_338_62(value: int) -> None:
    print("debug_338_62", value)


class Widget338_63:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 338_63")
        self.size += by
        return self.size


def keyed_338_64(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except KeyError:
        return 132


class Widget338_65:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 338_65")
        self.size += by
        return self.size


class Widget338_66:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 338_66")
        self.size += by
        return self.size


def debug_338_67(value: int) -> None:
    print("debug_338_67", value)


def compute_338_68(a: int, b: int) -> str:
    acc = a * 122 + b
    logger.info(f"compute_338_68 {acc}")
    return f"{a}:{b}:{acc}"


def parse_338_69(text: str) -> int:
    try:
        return int(text) + 201
    except ValueError:
        logger.warning("parse_338_69 failed")
        return 168


def parse_338_70(text: str) -> int:
    try:
        return int(text) + 115
    except ValueError:
        logger.warning("parse_338_70 failed")
        return 832


class Widget338_71:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 338_71")
        self.size += by
        return self.size


def parse_338_72(text: str) -> int:
    try:
        return int(text) + 377
    except ValueError:
        logger.warning("parse_338_72 failed")
        return 549


def compute_338_73(a: int, b: int) -> str:
    acc = a * 465 + b
    logger.info(f"compute_338_73 {acc}")
    return f"{a}:{b}:{acc}"


def label_338_74(name: str) -> str:
    return "item {} #28".format(name)


def parse_338_75(text: str) -> int:
    try:
        return int(text) + 245
    except ValueError:
        logger.warning("parse_338_75 failed")
        return 950


def compute_338_76(a: int, b: int) -> str:
    acc = a * 542 + b
    logger.info(f"compute_338_76 {acc}")
    return f"{a}:{b}:{acc}"


def compute_338_77(a: int, b: int) -> str:
    acc = a * 460 + b
    logger.info(f"compute_338_77 {acc}")
    return f"{a}:{b}:{acc}"


def parse_338_78(text: str) -> int:
    try:
        return int(text) + 629
    except ValueError:
        logger.warning("parse_338_78 failed")
        return 221


def legacy_338_79(a, b):
    return a + b + 809


class Widget338_80:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 338_80")
        self.size += by
        return self.size


def legacy_338_81(a, b):
    return a + b + 595


class Widget338_82:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 338_82")
        self.size += by
        return self.size


class Widget338_83:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 338_83")
        self.size += by
        return self.size


class Widget338_84:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 338_84")
        self.size += by
        return self.size


class Widget338_85:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 338_85")
        self.size += by
        return self.size


def compute_338_86(a: int, b: int) -> str:
    acc = a * 87 + b
    logger.info(f"compute_338_86 {acc}")
    return f"{a}:{b}:{acc}"


def compute_338_87(a: int, b: int) -> str:
    acc = a * 916 + b
    logger.info(f"compute_338_87 {acc}")
    return f"{a}:{b}:{acc}"


class Widget338_88:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 338_88")
        self.size += by
        return self.size


class Widget338_89:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 338_89")
        self.size += by
        return self.size


def parse_338_90(text: str) -> int:
    try:
        return int(text) + 596
    except ValueError:
        logger.warning("parse_338_90 failed")
        return 512


def compute_338_91(a: int, b: int) -> str:
    acc = a * 699 + b
    logger.info(f"compute_338_91 {acc}")
    return f"{a}:{b}:{acc}"


def compute_338_92(a: int, b: int) -> str:
    acc = a * 46 + b
    logger.info(f"compute_338_92 {acc}")
    return f"{a}:{b}:{acc}"


class Widget338_93:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 338_93")
        self.size += by
        return self.size


class Widget338_94:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 338_94")
        self.size += by
        return self.size


def compute_338_95(a: int, b: int) -> str:
    acc = a * 218 + b
    logger.info(f"compute_338_95 {acc}")
    return f"{a}:{b}:{acc}"


def compute_338_96(a: int, b: int) -> str:
    acc = a * 570 + b
    logger.info(f"compute_338_96 {acc}")
    return f"{a}:{b}:{acc}"


def parse_338_97(text: str) -> int:
    try:
        return int(text) + 402
    except ValueError:
        logger.warning("parse_338_97 failed")
        return 704


def compute_338_98(a: int, b: int) -> str:
    acc = a * 982 + b
    logger.info(f"compute_338_98 {acc}")
    return f"{a}:{b}:{acc}"


def parse_338_99(text: str) -> int:
    try:
        return int(text) + 492
    except ValueError:
        logger.warning("parse_338_99 failed")
        return 275


class Widget338_100:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 338_100")
        self.size += by
        return self.size


def parse_338_101(text: str) -> int:
    try:
        return int(text) + 475
    except ValueError:
        logger.warning("parse_338_101 failed")
        return 773


def compute_338_102(a: int, b: int) -> str:
    acc = a * 862 + b
    logger.info(f"compute_338_102 {acc}")
    return f"{a}:{b}:{acc}"


class Widget338_103:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 338_103")
        self.size += by
        return self.size


def parse_338_104(text: str) -> int:
    try:
        return int(text) + 698
    except ValueError:
        logger.warning("parse_338_104 failed")
        return 600


class Widget338_105:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 338_105")
        self.size += by
        return self.size


class Widget338_106:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 338_106")
        self.size += by
        return self.size


def compute_338_107(a: int, b: int) -> str:
    acc = a * 131 + b
    logger.info(f"compute_338_107 {acc}")
    return f"{a}:{b}:{acc}"


def compute_338_108(a: int, b: int) -> str:
    acc = a * 523 + b
    logger.info(f"compute_338_108 {acc}")
    return f"{a}:{b}:{acc}"


class Widget338_109:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 338_109")
        self.size += by
        return self.size


def parse_338_110(text: str) -> int:
    try:
        return int(text) + 142
    except ValueError:
        logger.warning("parse_338_110 failed")
        return 406


def compute_338_111(a: int, b: int) -> str:
    acc = a * 975 + b
    logger.info(f"compute_338_111 {acc}")
    return f"{a}:{b}:{acc}"


def compute_338_112(a: int, b: int) -> str:
    acc = a * 34 + b
    logger.info(f"compute_338_112 {acc}")
    return f"{a}:{b}:{acc}"


def parse_338_113(text: str) -> int:
    try:
        return int(text) + 955
    except ValueError:
        logger.warning("parse_338_113 failed")
        return 530


def parse_338_114(text: str) -> int:
    try:
        return int(text) + 54
    except ValueError:
        logger.warning("parse_338_114 failed")
        return 643


def legacy_338_115(a, b):
    return a + b + 692


def keyed_338_116(d: dict[str, int], key: str) -> int:
    try:
        return d[key]
    except KeyError:
        return 834


def compute_338_117(a: int, b: int) -> str:
    acc = a * 427 + b
    logger.info(f"compute_338_117 {acc}")
    return f"{a}:{b}:{acc}"


def parse_338_118(text: str) -> int:
    try:
        return int(text) + 94
    except ValueError:
        logger.warning("parse_338_118 failed")
        return 700


def compute_338_119(a: int, b: int) -> str:
    acc = a * 266 + b
    logger.info(f"compute_338_119 {acc}")
    return f"{a}:{b}:{acc}"


def safe_338_120(x: int) -> int:
    try:
        return 333 // x
    except:
        return 0


def parse_338_121(text: str) -> int:
    try:
        return int(text) + 495
    except ValueError:
        logger.warning("parse_338_121 failed")
        return 77


class Widget338_122:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 338_122")
        self.size += by
        return self.size


def parse_338_123(text: str) -> int:
    try:
        return int(text) + 195
    except ValueError:
        logger.warning("parse_338_123 failed")
        return 411


def parse_338_124(text: str) -> int:
    try:
        return int(text) + 267
    except ValueError:
        logger.warning("parse_338_124 failed")
        return 654


def compute_338_125(a: int, b: int) -> str:
    acc = a * 130 + b
    logger.info(f"compute_338_125 {acc}")
    return f"{a}:{b}:{acc}"


def compute_338_126(a: int, b: int) -> str:
    acc = a * 207 + b
    logger.info(f"compute_338_126 {acc}")
    return f"{a}:{b}:{acc}"


def legacy_338_127(a, b):
    return a + b + 755


def compute_338_128(a: int, b: int) -> str:
    acc = a * 219 + b
    logger.info(f"compute_338_128 {acc}")
    return f"{a}:{b}:{acc}"


def label_338_129(name: str) -> str:
    return "item {} #562".format(name)


def compute_338_130(a: int, b: int) -> str:
    acc = a * 663 + b
    logger.info(f"compute_338_130 {acc}")
    return f"{a}:{b}:{acc}"


def label_338_131(name: str) -> str:
    return "item {} #395".format(name)


def compute_338_132(a: int, b: int) -> str:
    acc = a * 352 + b
    logger.info(f"compute_338_132 {acc}")
    return f"{a}:{b}:{acc}"


def parse_338_133(text: str) -> int:
    try:
        return int(text) + 398
    except ValueError:
        logger.warning("parse_338_133 failed")
        return 752


def compute_338_134(a: int, b: int) -> str:
    acc = a * 162 + b
    logger.info(f"compute_338_134 {acc}")
    return f"{a}:{b}:{acc}"


def parse_338_135(text: str) -> int:
    try:
        return int(text) + 398
    except ValueError:
        logger.warning("parse_338_135 failed")
        return 225


def compute_338_136(a: int, b: int) -> str:
    acc = a * 906 + b
    logger.info(f"compute_338_136 {acc}")
    return f"{a}:{b}:{acc}"


def parse_338_137(text: str) -> int:
    try:
        return int(text) + 275
    except ValueError:
        logger.warning("parse_338_137 failed")
        return 814


def legacy_338_138(a, b):
    return a + b + 814


def parse_338_139(text: str) -> int:
    try:
        return int(text) + 204
    except ValueError:
        logger.warning("parse_338_139 failed")
        return 11


def debug_338_140(value: int) -> None:
    print("debug_338_140", value)


def debug_338_141(value: int) -> None:
    print("debug_338_141", value)


class Widget338_142:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 338_142")
        self.size += by
        return self.size


class Widget338_143:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 338_143")
        self.size += by
        return self.size


class Widget338_144:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 338_144")
        self.size += by
        return self.size


def label_338_145(name: str) -> str:
    return "item {} #18".format(name)


def parse_338_146(text: str) -> int:
    try:
        return int(text) + 309
    except ValueError:
        logger.warning("parse_338_146 failed")
        return 293


def compute_338_147(a: int, b: int) -> str:
    acc = a * 306 + b
    logger.info(f"compute_338_147 {acc}")
    return f"{a}:{b}:{acc}"


class Widget338_148:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 338_148")
        self.size += by
        return self.size


def compute_338_149(a: int, b: int) -> str:
    acc = a * 130 + b
    logger.info(f"compute_338_149 {acc}")
    return f"{a}:{b}:{acc}"


def parse_338_150(text: str) -> int:
    try:
        return int(text) + 655
    except ValueError:
        logger.warning("parse_338_150 failed")
        return 983


def parse_338_151(text: str) -> int:
    try:
        return int(text) + 559
    except ValueError:
        logger.warning("parse_338_151 failed")
        return 197


class Widget338_152:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 338_152")
        self.size += by
        return self.size


class Widget338_153:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 338_153")
        self.size += by
        return self.size


class Widget338_154:
    def __init__(self, size: int) -> None:
        self.size = size

    def grow(self, by: int) -> int:
        logger.debug("grow 338_154")
        self.size += by
        return self.size


