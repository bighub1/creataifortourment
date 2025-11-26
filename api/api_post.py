from flask import Blueprint, jsonify, request
from database import execute_commit
import uuid
# ⬇️ Import ตัวล็อคที่เราสร้างเอง
from api.api_auth import login_required 

post_bp = Blueprint('api_post', __name__)

# 1. เพิ่มนักเรียน (แปะ @login_required ไว้ข้างบน)
@post_bp.route('/api/add-student', methods=['POST'])
@login_required  # 🔒 ล็อคแล้ว!
def add_student():
    d = request.json
    sql = "INSERT INTO student (std_id, stdname, stdlastname, department, year, stdgroup) VALUES (%s, %s, %s, %s, %s, %s)"
    val = (d['std_id'], d['stdname'], d['stdlastname'], d['department'], d['year'], d['stdgroup'])
    ok, msg = execute_commit(sql, val)
    return jsonify({"status": "success" if ok else "error", "message": msg})

# 2. เพิ่มอาจารย์
@post_bp.route('/api/add-teacher', methods=['POST'])
@login_required  # 🔒 ล็อคแล้ว!
def add_teacher():
    d = request.json
    t_id = f"T-{str(uuid.uuid4())[:8]}"
    sql = "INSERT INTO teacher (teacher_id, teacher_name, teacher_lastname, department, maximum_teaching_hours_per_week) VALUES (%s, %s, %s, %s, %s)"
    val = (t_id, d['teacher_name'], d['teacher_lastname'], d['department'], d.get('max_hours', 20))
    ok, msg = execute_commit(sql, val)
    return jsonify({"status": "success" if ok else "error", "message": msg})

# 3. เพิ่มรายวิชา
@post_bp.route('/api/add-subject', methods=['POST'])
@login_required  # 🔒 ล็อคแล้ว!
def add_subject():
    d = request.json
    sql = "INSERT INTO subject (subject_id, subject_name, theory, lab, credit, teacher_1, teacher_2, teacher_3, teacher_4, teacher_5) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"
    val = (d['subject_id'], d['subject_name'], d.get('theory',0), d.get('lab',0), d.get('credit',0), d.get('teacher_1',''), d.get('teacher_2',''), d.get('teacher_3',''), d.get('teacher_4',''), d.get('teacher_5',''))
    ok, msg = execute_commit(sql, val)
    return jsonify({"status": "success" if ok else "error", "message": msg})

# 4. เพิ่มห้องเรียน
@post_bp.route('/api/add-classroom', methods=['POST'])
@login_required  # 🔒 ล็อคแล้ว!
def add_classroom():
    d = request.json
    sql = "INSERT INTO classroom (classroom, classroomType, classroomseat, department, classroombuilding) VALUES (%s, %s, %s, %s, %s)"
    val = (d['classroom_code'], d.get('room_type',''), d.get('capacity',40), d.get('department',''), d.get('building',''))
    ok, msg = execute_commit(sql, val)
    return jsonify({"status": "success" if ok else "error", "message": msg})