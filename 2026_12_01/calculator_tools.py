"""自訂模組範例：簡易結帳計算工具

對應教學文件：2026_12_01/模組.md
直接執行方式：uv run python 2026_12_01/calculator_tools.py
"""

STORE_NAME = "Python 活力果汁點心舖"


def calc_total(price: int, quantity: int) -> int:
    """計算商品總價"""
    return price * quantity


def apply_discount(amount: int, discount_rate: float = 0.9) -> int:
    """套用折扣並回傳四捨五入後的整數金額"""
    return round(amount * discount_rate)


# ------------------------------------------------------------------------------
# 身分證檢查：只有「直接執行這個檔案」時，__name__ 才會是 "__main__"
# 若是被其他程式 import，__name__ 會變成 "calculator_tools"，以下區塊不會執行
# ------------------------------------------------------------------------------
if __name__ == "__main__":
    print("=" * 50)
    print(f"目前直接執行 calculator_tools.py（__name__ = {__name__!r}）")
    print("=" * 50)

    subtotal = calc_total(60, 3)
    final_price = apply_discount(subtotal, 0.85)
    print(f"測試計算：3 杯 60 元果汁，打 85 折後為 {final_price} 元")
