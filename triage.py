import re
from typing import Literal

from pydantic import BaseModel, Field


class Request(BaseModel):
    intent: Literal["order", "stock", "cancel", "return", "shipping", "unknown"]
    order_id: str | None = Field(None, pattern=r"^DH[0-9]{3,8}$")
    phone: str | None = Field(None, pattern=r"^0[35789][0-9]{8}$")


def classify(question: str) -> Request:
    text = question.lower()
    order = re.search(r"\bdh[0-9]{3,8}\b", text)
    phone = re.search(r"\b0[35789](?:[ .-]?[0-9]){8}\b", text)
    rules = [
        ("cancel", r"hủy|huỷ|huy don"),
        ("return", r"đổi|trả hàng|hoàn tiền"),
        ("shipping", r"phí (ship|giao|vận chuyển)|tiền ship"),
        ("stock", r"còn|tồn kho|hết hàng|trong kho"),
        ("order", r"đơn|dh[0-9]|giao tới đâu"),
    ]
    intent = next((name for name, pattern in rules if re.search(pattern, text)), "unknown")
    return Request(intent=intent, order_id=order[0].upper() if order else None,
                   phone=re.sub(r"\D", "", phone[0]) if phone else None)
