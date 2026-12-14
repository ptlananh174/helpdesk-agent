from agent import run

questions = [
    "Đơn DH101 của mình đến đâu rồi? SĐT 0900000001",
    "Sổ Mây SM01 còn hàng không?",
    "Kiểm tra giúp mình đơn DH102 với.",
]

for number, question in enumerate(questions, 1):
    print(f"Câu {number}: {question}")
    print(run(question))
    print()
