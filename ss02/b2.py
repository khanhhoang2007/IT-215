# Phần 1: Phân tích lỗi
# 1. Endpoint hiện tại trong source code là gì?

# Endpoint hiện tại là:

# @app.get("/student")

# Khi gửi request:

# GET /student

# FastAPI sẽ gọi hàm:

# def get_student():
# 2. Vì sao khi gọi GET /students lại bị lỗi 404 Not Found?

# Trong source code chỉ khai báo endpoint:

# @app.get("/student")

# Trong khi khách hàng yêu cầu:

# GET /students

# Do không tồn tại endpoint /students nên FastAPI trả về lỗi:

# 404 Not Found
# 3. Vì sao tên endpoint /student chưa phù hợp với yêu cầu lấy danh sách sinh viên?

# Endpoint /student là danh từ số ít, thường dùng để thao tác với một sinh viên.

# Trong khi yêu cầu nghiệp vụ là lấy toàn bộ danh sách sinh viên nên endpoint cần ở dạng số nhiều.

# Do đó:

# /student

# chưa phù hợp.

# Endpoint đúng nên là:

# /students
# 4. Vì sao dòng return students[0] chưa đúng với yêu cầu nghiệp vụ?

# Dòng lệnh:

# return students[0]

# chỉ trả về phần tử đầu tiên trong danh sách.

# Kết quả nhận được là:

# {
#     "id": 1,
#     "name": "An"
# }

# Trong khi yêu cầu của khách hàng là trả về toàn bộ danh sách sinh viên.

# Vì vậy cần trả về:

# return students
# 5. API đúng theo yêu cầu khách hàng nên có đường dẫn là gì?

# Đường dẫn đúng là:

# GET /students

# Đây là endpoint đúng chuẩn RESTful để lấy danh sách sinh viên.

# Phần 2: Sửa lỗi
# Mã nguồn sau khi sửa
# from fastapi import FastAPI

# app = FastAPI()

# students = [
#     {"id": 1, "name": "An"},
#     {"id": 2, "name": "Binh"},
#     {"id": 3, "name": "Cuong"}
# ]

# @app.get("/students")
# def get_students():
#     return students
# Kết quả sau khi sửa

# Khi gửi request:

# GET /students

# Hệ thống sẽ trả về:

# [
#     {
#         "id": 1,
#         "name": "An"
#     },
#     {
#         "id": 2,
#         "name": "Binh"
#     },
#     {
#         "id": 3,
#         "name": "Cuong"
#     }
# ]
