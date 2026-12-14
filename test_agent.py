import unittest

from agent import run
from triage import Request
from pydantic import ValidationError


class AgentTests(unittest.TestCase):
    def test_order(self):
        self.assertIn("đang giao", run("Đơn dh101 090 000 0001"))

    def test_wrong_phone(self):
        self.assertNotIn("đang giao", run("Đơn DH101 0900000002"))

    def test_missing_phone(self):
        self.assertNotIn("track_order", run("Đơn DH101"))

    def test_stock(self):
        self.assertIn("còn 12", run("sm01 còn không?"))
        self.assertIn("hết hàng", run("BM02 còn không?"))
        self.assertIn("Không tìm thấy", run("XY99 còn không?"))

    def test_loop(self):
        trace = run("Tồn kho", planner=lambda *_: ("check_stock", ("SM01",)))
        self.assertEqual(trace.count("check_stock"), 2)
        self.assertIn("Phát hiện lặp", trace)

    def test_budget(self):
        self.assertIn("Hết ngân sách", run("SM01 còn không?", budget=1))

    def test_schema(self):
        with self.assertRaises(ValidationError):
            Request(intent="order", phone="123")

    def test_handoff(self):
        for question in ["Hủy đơn DH101", "Đổi sổ", "Phí ship?", "Xin chào"]:
            self.assertIn("nhân viên", run(question))
