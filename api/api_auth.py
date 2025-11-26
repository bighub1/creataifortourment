from flask import Blueprint, jsonify, request, session
from database import execute_query
from werkzeug.security import check_password_hash
from functools import wraps

auth_bp = Blueprint('auth', __name__)

# --- 🔒 ตัวล็อค (Decorator) ---
# ฟังก์ชันนี้เอาไว้แปะหัว API ที่ห้ามคนนอกเข้า
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        # เช็คว่าใน Session มี user_id ฝังอยู่ไหม
        if 'user_id' not in session:
            return jsonify({"status": "error", "message": "กรุณาเข้าสู่ระบบก่อน (Unauthorized)"}), 401
        return f(*args, **kwargs)
    return decorated_function

# --- 🔑 API Login ---
@auth_bp.route('/api/login', methods=['POST'])
def login():
    data = request.json
    email = data.get('email')
    password = data.get('password')

    # 1. ดึงข้อมูลจาก DB
    sql = "SELECT * FROM admin WHERE email = %s"
    result = execute_query(sql, (email,))

    if result:
        user = result[0]
        # 2. เช็ค Password (ที่ Hash ไว้)
        if check_password_hash(user['password'], password):
            # ✅ ผ่าน! ฝังข้อมูลลง Session (Cookie)
            session['user_id'] = user['id']
            session['user_name'] = user['name']
            return jsonify({"status": "success", "message": "Login สำเร็จ!"})

    return jsonify({"status": "error", "message": "Email หรือ Password ผิด"}), 401

# --- 🚪 API Logout ---
@auth_bp.route('/api/logout', methods=['POST'])
def logout():
    session.clear() # ล้างข้อมูล Session
    return jsonify({"status": "success", "message": "Logout เรียบร้อย"})