"""snack_shop 套件內的「點心部」模組

示範如何在套件內部使用「相對匯入 (from .drinks import ...)」呼叫同套件的其他模組。
"""

from .drinks import order_juice


def order_cookie(flavor: str = "原味") -> str:
    """製作一份手工餅乾"""
    return f"🍪 現烤「{flavor}手工餅乾」出爐！"


def order_combo(juice_flavor: str, cookie_flavor: str = "巧克力") -> str:
    """組合一套下午茶套餐（結合飲料部與點心部）"""
    drink_msg = order_juice(juice_flavor, size="大杯")
    cookie_msg = order_cookie(cookie_flavor)
    return f"🎁 下午茶套餐準備完成：\n   - {drink_msg}\n   - {cookie_msg}"
