import re
import sys
from collections import Counter

from tools import check_stock, track_order
from triage import classify

TOOLS = {"track_order": track_order, "check_stock": check_stock}


def plan(question, request, history):
    if history:
        return history[-1]
    if request.intent == "order":
        if not request.order_id or not request.phone:
            return "Bạn gửi mã đơn và số điện thoại đặt hàng để mình kiểm tra nhé."
        return "track_order", (request.order_id, request.phone)
    if request.intent == "stock":
        sku = re.search(r"\b(?!DH)[A-Z]{2}[0-9]{2,5}\b", question.upper())
        if not sku:
            return "Bạn cho mình xin mã sản phẩm, ví dụ SM01 nhé."
        return "check_stock", (sku[0],)
    return "Yêu cầu này cần nhân viên hỗ trợ. Bạn vui lòng liên hệ Tiệm Giấy Mây."


def run(question, budget=8, planner=plan):
    request = classify(question)
    trace = [f"Ý định: {request.intent}"]
    history = []
    calls = Counter()
    for step in range(1, budget + 1):
        action = planner(question, request, history)
        if isinstance(action, str):
            trace.append(f"Bước {step} · Trả lời: {action}")
            break
        name, args = action
        calls[action] += 1
        if calls[action] >= 3:
            trace.append(f"Bước {step} · Phát hiện lặp. Cần nhân viên hỗ trợ.")
            break
        result = TOOLS[name](*args)
        history.append(result)
        trace.append(f"Bước {step} · {name} → {result}")
    else:
        trace.append("Hết ngân sách bước. Cần nhân viên hỗ trợ.")
    return "\n".join(trace)


if __name__ == "__main__":
    print(run(" ".join(sys.argv[1:]) or input("Câu hỏi: ")))
