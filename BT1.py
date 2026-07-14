# profile = relationship("Profile", back_populates="student")

# Nguyên nhân gây lỗi: Mặc định trong SQLAlchemy, relationship() thiết lập mối quan hệ theo dạng 1 - Nhiều (1 - N). Nếu không cấu hình thuộc tính uselist=False ở phía bảng mục tiêu (bảng không giữ khóa ngoại), SQLAlchemy sẽ coi thuộc tính profile là một danh sách (list), cho phép một sinh viên liên kết với nhiều hồ sơ cá nhân.

# Cách khắc phục: Thêm tham số uselist=False vào cấu hình relationship("Profile", ...) trong lớp Student. Đồng thời, cân nhắc thêm ràng buộc unique=True cho student_id trong model Profile ở tầng DB để đảm bảo tính toàn vẹn dữ liệu tuyệt đối.

# students = relationship("Student", back_populates="department_id")

# Tại Student:
# courses = relationship("Course", back_populates="students")

# # Tại Course:
# students = relationship("Student", back_populates="courses")

from sqlalchemy import Column, Integer, String, ForeignKey, Table
from sqlalchemy.orm import relationship
from database import Base # Giả định Base đã được khai báo từ hệ thống

# 1. Bảng trung gian cho quan hệ Nhiều - Nhiều (Student - Course)
student_course = Table(
    "student_course", 
    Base.metadata,
    Column("student_id", Integer, ForeignKey("students.id"), primary_key=True),
    Column("course_id", Integer, ForeignKey("courses.id"), primary_key=True)
)

# 2. Khai báo các Model
class Department(Base):
    __tablename__ = "departments"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    
    # ĐÃ SỬA: back_populates trỏ đúng vào thuộc tính relationship "department" của Student
    students = relationship("Student", back_populates="department")


class Student(Base):
    __tablename__ = "students"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), nullable=False)
    
    # Quan hệ 1 - N với Department
    department_id = Column(Integer, ForeignKey("departments.id"))
    department = relationship("Department", back_populates="students")
    
    # ĐÃ SỬA: Thêm uselist=False để bắt buộc đây là quan hệ 1 - 1 duy nhất
    profile = relationship("Profile", back_populates="student", uselist=False)
    
    # ĐÃ SỬA: Thêm tham số secondary để chỉ định bảng trung gian cho quan hệ N - N
    courses = relationship("Course", secondary=student_course, back_populates="students")


class Profile(Base):
    __tablename__ = "profiles"
    
    id = Column(Integer, primary_key=True, index=True)
    bio = Column(String(255))
    
    # Cải tiến: Thêm unique=True ở tầng DB để đảm bảo tính toàn vẹn 1-1 chặt chẽ hơn
    student_id = Column(Integer, ForeignKey("students.id"), unique=True)
    student = relationship("Student", back_populates="profile")


class Course(Base):
    __tablename__ = "courses"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100), nullable=False)
    
    # ĐÃ SỬA: Thêm tham số secondary để đồng bộ chính xác quan hệ N - N ngược lại với Student
    students = relationship("Student", secondary=student_course, back_populates="courses")