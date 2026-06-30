'''
Phần 1:
1. Endpoint hiện tại có là Path Parameter
2. Path Parameter trong bài này là {status}
3. Khi gọi /orders/status/pending, biến status nhận giá trị pending
4. API hiện tại trả về sai dữ liệu vì nó đanh nhận hết cả danh sách chứ không lọc
5. Dòng code đang khiến API bỏ qua giá trị status là return orders
'''

from fastapi import FastAPI, HTTPException

app = FastAPI()

orders = [
    {"id": 1, "customer_name": "Nguyễn Văn An", "total": 250000, "status": "pending"},
    {"id": 2, "customer_name": "Trần Thị Bình", "total": 500000, "status": "paid"},
    {"id": 3, "customer_name": "Lê Văn Cường", "total": 150000, "status": "cancelled"},
    {"id": 4, "customer_name": "Phạm Thị Dung", "total": 320000, "status": "pending"}
]

@app.get("/orders/status/{status}")
def get_orders_by_status(status: str):
    result = [o for o in orders if o["status"] == status]
    return result if result else {"message": "Trạng thái đơn hàng không hợp lệ"}