import json
from pathlib import Path

DATA = Path(__file__).parent / "data"


def track_order(order_id: str, phone: str) -> str:
    orders = json.loads((DATA / "orders.json").read_text(encoding="utf-8"))
    order = orders.get(order_id)
    if not order or order["phone"] != phone:
        return "Không xác minh được đơn. Bạn kiểm tra lại mã đơn và số điện thoại nhé."
    return f"Đơn {order_id} {order['status'].lower()}."


def check_stock(sku: str) -> str:
    stock = json.loads((DATA / "stock.json").read_text(encoding="utf-8"))
    item = stock.get(sku)
    if not item:
        return "Không tìm thấy mã sản phẩm trong danh mục."
    count = item["quantity"]
    status = f"còn {count} sản phẩm" if count else "đã hết hàng"
    return f"{item['name']} ({sku}) {status}."
