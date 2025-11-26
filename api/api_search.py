from flask import Blueprint, jsonify, request
from database import execute_query

search_bp = Blueprint('api_search', __name__)

# ---------------------------------------------------------
# 🔍 1. ค้นหานักเรียน (ตามรูปที่ 2)
# เงื่อนไข: รหัสนักศึกษา, ชื่อ, นามสกุล, ระดับชั้น, ห้อง/กลุ่ม, แผนกวิชา
# ---------------------------------------------------------
@search_bp.route('/api/search/student', methods=['GET'])
def search_student():
    # รับค่าจาก URL Query String (เช่น ?std_id=66209&stdname=สมชาย)
    std_id = request.args.get('std_id')
    name = request.args.get('stdname')
    lastname = request.args.get('stdlastname')
    year = request.args.get('year')     # ระดับชั้น
    group = request.args.get('group')   # ห้อง/กลุ่มเรียน
    dept = request.args.get('department')

    # สร้าง SQL แบบ Dynamic
    sql = "SELECT * FROM student WHERE 1=1"
    params = []

    if std_id:
        sql += " AND std_id LIKE %s"
        params.append(f"%{std_id}%")
    if name:
        sql += " AND stdname LIKE %s"
        params.append(f"%{name}%")
    if lastname:
        sql += " AND stdlastname LIKE %s"
        params.append(f"%{lastname}%")
    if year:
        sql += " AND year = %s"
        params.append(year)
    if group:
        sql += " AND stdgroup = %s"
        params.append(group)
    if dept:
        sql += " AND department LIKE %s"
        params.append(f"%{dept}%")

    result = execute_query(sql, tuple(params))
    return jsonify(result)


# ---------------------------------------------------------
# 🔍 2. ค้นหาอาจารย์ (ตามรูปที่ 4)
# เงื่อนไข: ชื่อ, นามสกุล, แผนกวิชา
# ---------------------------------------------------------
@search_bp.route('/api/search/teacher', methods=['GET'])
def search_teacher():
    name = request.args.get('teacher_name')
    lastname = request.args.get('teacher_lastname')
    dept = request.args.get('department')

    sql = "SELECT * FROM teacher WHERE 1=1"
    params = []

    if name:
        sql += " AND teacher_name LIKE %s"
        params.append(f"%{name}%")
    if lastname:
        sql += " AND teacher_lastname LIKE %s"
        params.append(f"%{lastname}%")
    if dept:
        sql += " AND department LIKE %s"
        params.append(f"%{dept}%")

    result = execute_query(sql, tuple(params))
    return jsonify(result)


# ---------------------------------------------------------
# 🔍 3. ค้นหาห้องเรียน (ตามรูปที่ 1)
# เงื่อนไข: รหัส/ชื่อห้อง, ประเภทห้อง, อาคาร, แผนกที่ดูแล
# ---------------------------------------------------------
@search_bp.route('/api/search/classroom', methods=['GET'])
def search_classroom():
    room = request.args.get('classroom')
    r_type = request.args.get('type')
    building = request.args.get('building')
    dept = request.args.get('department')

    sql = "SELECT * FROM classroom WHERE 1=1"
    params = []

    if room:
        sql += " AND classroom LIKE %s"
        params.append(f"%{room}%")
    if r_type:
        sql += " AND classroomType LIKE %s"
        params.append(f"%{r_type}%")
    if building:
        sql += " AND classroombuilding LIKE %s"
        params.append(f"%{building}%")
    if dept:
        sql += " AND department LIKE %s"
        params.append(f"%{dept}%")

    result = execute_query(sql, tuple(params))
    return jsonify(result)


# ---------------------------------------------------------
# 🔍 4. ค้นหารายวิชา (ตามรูปที่ 3)
# เงื่อนไข: รหัสวิชา, ชื่อวิชา, ครูผู้สอน
# ---------------------------------------------------------
@search_bp.route('/api/search/subject', methods=['GET'])
def search_subject():
    sub_id = request.args.get('subject_id')
    sub_name = request.args.get('subject_name')
    teacher = request.args.get('teacher') # ค้นหาจากครู 5 คน

    sql = "SELECT * FROM subject WHERE 1=1"
    params = []

    if sub_id:
        sql += " AND subject_id LIKE %s"
        params.append(f"%{sub_id}%")
    if sub_name:
        sql += " AND subject_name LIKE %s"
        params.append(f"%{sub_name}%")
    if teacher:
        # ค้นหาว่าชื่อครูไปโผล่ในช่อง teacher_1 ถึง teacher_5 หรือไม่
        sql += """ AND (teacher_1 LIKE %s OR teacher_2 LIKE %s OR 
                        teacher_3 LIKE %s OR teacher_4 LIKE %s OR teacher_5 LIKE %s)"""
        t_val = f"%{teacher}%"
        params.extend([t_val, t_val, t_val, t_val, t_val])

    result = execute_query(sql, tuple(params))
    return jsonify(result)