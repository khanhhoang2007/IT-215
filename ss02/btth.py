from fastapi import FastAPI, HTTPException

app = FastAPI(title="Course API", description="API quản lý khóa học", version="1.0.0")

courses = [
    {
        "id": 1,
        "code": "PY101",
        "name": "Python Basic",
        "level": "beginner",
        "price": 1500000,
    },
    {
        "id": 2,
        "code": "FA101",
        "name": "FastAPI Basic",
        "level": "beginner",
        "price": 2000000,
    },
    {
        "id": 3,
        "code": "JS101",
        "name": "JavaScript Basic",
        "level": "beginner",
        "price": 1800000,
    },
]


# API 1: Kiểm tra hệ thống
@app.get("/health")
def health():
    return {"message": "API is running"}


# API 2: Lấy danh sách khóa học
@app.get("/courses")
def get_courses():
    return courses


# API 3: Xem chi tiết khóa học
@app.get("/courses/{course_id}")
def get_course(course_id: int):

    # course_id <= 0
    if course_id <= 0:
        raise HTTPException(status_code=400, detail="course_id must be greater than 0")

    # Tìm khóa học
    for course in courses:
        if course["id"] == course_id:
            return course

    # Không tìm thấy
    raise HTTPException(status_code=404, detail="Course not found")
