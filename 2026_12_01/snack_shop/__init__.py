"""snack_shop 套件的「管理員 / 接待櫃檯」(__init__.py)

當外部程式匯入 snack_shop 時，Python 會先執行這個檔案。
我們可以把最常用的功能從子模組拉出來，讓外部呼叫更簡潔！
"""

from .drinks import order_juice
from .snacks import order_combo, order_cookie

__all__ = ["order_juice", "order_cookie", "order_combo"]
