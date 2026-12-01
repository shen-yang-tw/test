"""Python Module（模組）與 Package（套件）示範程式

對應教學文件：2026_12_01/模組.md
執行方式：uv run python 2026_12_01/module_package_example.py
"""

# ------------------------------------------------------------------------------
# 第一區：匯入 Python 內建模組（Standard Library）
# ------------------------------------------------------------------------------
import math  # 寫法 1：整盒借來
import random as rd  # 寫法 2：幫工具盒取綽號（別名）
from datetime import date  # 寫法 3：只拿盒子裡的特定工具

# ------------------------------------------------------------------------------
# 第二區：匯入自訂模組與自訂套件
# ------------------------------------------------------------------------------
import calculator_tools
from calculator_tools import apply_discount, calc_total

import snack_shop.drinks
from snack_shop import order_combo, order_juice  # 透過 __init__.py 接待櫃檯匯入


def print_section(title: str) -> None:
    """印出清楚的章節分隔線，方便閱讀終端機輸出"""
    print("\n" + "=" * 60)
    print(f"【{title}】")
    print("=" * 60)


# ==============================================================================
# 第一階：使用 Python 內建的工具盒（Module）
# ==============================================================================
print_section("第一階：使用 Python 內建模組 (math, random, datetime)")

radius = 5
circle_area = math.pi * (radius ** 2)
print(f"半徑 {radius} 的圓面積：{circle_area:.2f}（使用 math.pi）")

lucky_fruit = rd.choice(["蘋果", "鳳梨", "芒果", "西瓜"])
print(f"今日幸運水果：{lucky_fruit}（使用 random as rd）")

today = date.today()
print(f"今天的日期：{today}（使用 from datetime import date）")


# ==============================================================================
# 第二階：使用自訂模組 calculator_tools 與觀察 __name__
# ==============================================================================
print_section("第二階：匯入自訂模組 calculator_tools")

print(f"店家名稱：{calculator_tools.STORE_NAME}")
total = calc_total(price=80, quantity=2)
discounted = apply_discount(total, discount_rate=0.9)
print(f"2 杯 80 元飲料，打 9 折後金額：{discounted} 元")

# 觀察身分證變數 __name__ 的變化
print(f"\n👉 本主程式的 __name__ 是：{__name__!r}")
print(f"👉 被匯入模組的 calculator_tools.__name__ 是：{calculator_tools.__name__!r}")
print("（因為 calculator_tools 是被 import 進來的，所以它的測試區塊不會自動跑出來！）")


# ==============================================================================
# 第三階：使用自訂套件 snack_shop (Package)
# ==============================================================================
print_section("第三階：匯入自訂套件 snack_shop")

# 寫法 A：明確指定「套件.子模組」
print("1. 透過子模組路徑呼叫：")
print("  ", snack_shop.drinks.order_juice("芭樂檸檬"))

# 寫法 B：透過 __init__.py 接待櫃檯，直接從套件名稱匯入常用函式
print("\n2. 透過 __init__.py 統一出口呼叫：")
print("  ", order_juice(lucky_fruit, size="大杯"))
print("  ", order_combo(juice_flavor="芒果", cookie_flavor="抹茶"))
