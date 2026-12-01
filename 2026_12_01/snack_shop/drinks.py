"""snack_shop 套件內的「飲料部」模組"""


def order_juice(flavor: str, size: str = "中杯") -> str:
    """製作一杯指定口味與大小的果汁"""
    return f"🥤 現打 {size}「{flavor}汁」完成！"
