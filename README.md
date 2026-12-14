# Helpdesk Agent · Tiệm Giấy Mây

Tiệm Giấy Mây là cửa hàng văn phòng phẩm hư cấu. Khách thường gửi 5 loại yêu cầu sau.

| Yêu cầu | Ví dụ | Cách xử lý |
|---|---|---|
| Tra đơn hàng | Đơn DH101 đến đâu rồi? | Tra mã đơn và đối chiếu số điện thoại |
| Tra tồn kho | Sổ Mây SM01 còn hàng không? | Đọc số lượng theo mã sản phẩm |
| Hủy đơn | Hủy đơn DH102 giúp mình | Chuyển nhân viên |
| Đổi trả | Mình muốn đổi sổ | Chuyển nhân viên |
| Hỏi phí giao hàng | Phí ship bao nhiêu? | Chuyển nhân viên |

POC chỉ đọc dữ liệu giả. Khi cần nhân viên, chương trình in thông báo, chưa tạo phiếu hỗ trợ.

## Chạy với Python 3.10 trở lên

Từ thư mục gốc, chạy các lệnh sau trong môi trường Python của bạn.

```sh
python -m pip install -r requirements.txt
python agent.py "Đơn DH101 của mình đến đâu rồi? SĐT 0900000001"
python agent.py "SM01 còn hàng không?"
python -m unittest -v
```

Agent chạy ngoại tuyến sau khi cài Pydantic. Bộ phân loại dùng từ khóa tiếng Việt và biểu thức chính quy, không cần API key. Mỗi lần chạy xử lý một yêu cầu. Hãy nhập lại cả câu kèm thông tin còn thiếu khi được hỏi.

Theo mô hình s1_03, mỗi bước chọn gọi công cụ hoặc trả lời dựa trên kết quả đã nhận. Theo s1_04, vòng lặp giới hạn 8 bước kể cả bước trả lời và chặn lần thứ ba khi tên công cụ và tham số trùng nhau trong cùng lượt chạy. Test dùng bộ lập kế hoạch giả để mô phỏng lỗi lặp.

Chạy lại ba câu mẫu bằng `python demo.py > runs/buoi1.txt`. Các số điện thoại trong ví dụ là dữ liệu giả.
