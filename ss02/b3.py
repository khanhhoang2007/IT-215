# Bài làm
# Phần 1: Báo cáo phân tích
# 1. Input của bài toán là gì?

# Input là danh sách sinh viên:

# students = [
#     {"id": 1, "name": "An", "status": "active"},
#     {"id": 2, "name": "Binh", "status": "inactive"},
#     {"id": 3, "name": "Cuong", "status": "active"},
#     {"id": 4, "name": "Dung", "status": "pending"}
# ]
# 2. Output mong muốn là gì?

# API trả về danh sách các sinh viên có trạng thái "active".

# Nếu có sinh viên đang học:

# {
#     "message": "Danh sách sinh viên đang học",
#     "data": [
#         {
#             "id": 1,
#             "name": "An",
#             "status": "active"
#         },
#         {
#             "id": 3,
#             "name": "Cuong",
#             "status": "active"
#         }
#     ]
# }

# Nếu không có sinh viên đang học:

# {
#     "message": "Không có sinh viên đang học",
#     "data": []
# }
# 3. Điều kiện nào dùng để xác định sinh viên đang học?

# Điều kiện là:

# student["status"] == "active"

# Chỉ những sinh viên có trạng thái "active" mới được đưa vào kết quả.

# 4. Các bước xử lý API GET /students/active
# Nhận request GET /students/active.
# Duyệt toàn bộ danh sách students.
# Lọc các sinh viên có status == "active".
# Nếu danh sách rỗng thì trả về thông báo không có sinh viên đang học.
# Nếu có dữ liệu thì trả về thông báo cùng danh sách sinh viên đang học.
# Phần 2: Triển khai code
# from fastapi import FastAPI

# app = FastAPI()

# students = [
#     {"id": 1, "name": "An", "status": "active"},
#     {"id": 2, "name": "Binh", "status": "inactive"},
#     {"id": 3, "name": "Cuong", "status": "active"},
#     {"id": 4, "name": "Dung", "status": "pending"}
# ]

# @app.get("/students/active")
# def get_active_students():
#     active_students = [
#         student for student in students
#         if student["status"] == "active"
#     ]

#     if not active_students:
#         return {
#             "message": "Không có sinh viên đang học",
#             "data": []
#         }

#     return {
#         "message": "Danh sách sinh viên đang học",
#         "data": active_students
#     }
# Kết quả mong đợi

# Khi gọi:

# GET /students/active

# API trả về:

# {
#     "message": "Danh sách sinh viên đang học",
#     "data": [
#         {
#             "id": 1,
#             "name": "An",
#             "status": "active"
#         },
#         {
#             "id": 3,
#             "name": "Cuong",
#             "status": "active"
#         }
#     ]
# }

# Nếu không có sinh viên nào có trạng thái "active" thì API trả về:

# {
#     "message": "Không có sinh viên đang học",
#     "data": []
# }
