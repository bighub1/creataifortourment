from flask import Blueprint, jsonify, request
from database import execute_query

get_bp = Blueprint('api_get', __name__)

# ---------------------------------------------------
# 📊 กลุ่มสถิติ (1-4)
# ---------------------------------------------------
@get_bp.route('/api/1/student-count', methods=['GET'])
def api_1():
    res = execute_query("SELECT COUNT(*) as c FROM (SELECT DISTINCT department, year, stdgroup FROM student) as g")
    return jsonify({"count": res[0]['c'] if res else 0})

@get_bp.route('/api/2/teacher-count', methods=['GET'])
def api_2():
    res = execute_query("SELECT COUNT(teacher_id) as c FROM teacher")
    return jsonify({"count": res[0]['c'] if res else 0})

@get_bp.route('/api/3/subject-count', methods=['GET'])
def api_3():
    res = execute_query("SELECT COUNT(DISTINCT subject_id) as c FROM subject")
    return jsonify({"count": res[0]['c'] if res else 0})

@get_bp.route('/api/4/room-count', methods=['GET'])
def api_4():
    res = execute_query("SELECT COUNT(classroom) as c FROM classroom")
    return jsonify({"count": res[0]['c'] if res else 0})

# ---------------------------------------------------
# 📅 กลุ่มตารางสอน (5-7)
# ---------------------------------------------------
@get_bp.route('/api/5/full-schedule', methods=['GET'])
def api_5():
    return jsonify(execute_query("SELECT * FROM final_schedule ORDER BY group_department, group_year, group_number, time_slot"))

@get_bp.route('/api/6/teacher-schedule/<string:name>', methods=['GET'])
def api_6(name):
    return jsonify(execute_query("SELECT * FROM final_schedule WHERE teacher_name LIKE %s ORDER BY time_slot", (f"%{name}%",)))

@get_bp.route('/api/7/student-schedule', methods=['GET'])
def api_7():
    dept, year, group = request.args.get('dept'), request.args.get('year'), request.args.get('group')
    return jsonify(execute_query("SELECT * FROM final_schedule WHERE group_department=%s AND group_year=%s AND group_number=%s ORDER BY time_slot", (dept, year, group)))

# ---------------------------------------------------
# 📚 กลุ่มข้อมูลรายวิชา (8-11)
# ---------------------------------------------------
@get_bp.route('/api/8/subject-codes', methods=['GET'])
def api_8(): return jsonify(execute_query("SELECT subject_id FROM subject"))

@get_bp.route('/api/9/subject-names', methods=['GET'])
def api_9(): return jsonify(execute_query("SELECT subject_name FROM subject"))

@get_bp.route('/api/10/theory-hours', methods=['GET'])
def api_10(): return jsonify(execute_query("SELECT subject_id, theory FROM subject"))

@get_bp.route('/api/11/lab-hours', methods=['GET'])
def api_11(): return jsonify(execute_query("SELECT subject_id, lab FROM subject"))