from flask import Blueprint, jsonify
import ga_logic
from database import save_schedule_to_db

ga_bp = Blueprint('api_ga', __name__)

@ga_bp.route('/generate_schedule', methods=['GET'])
def trigger_ga():
    print("--- 🚀 เริ่มต้นจัดตารางสอน... ---")
    ga_logic.load_ga_data()
    
    if not ga_logic.JOBS_TO_SCHEDULE: 
        return jsonify({"status": "error", "message": "ไม่พบข้อมูลวิชาลงทะเบียน"})
    
    best_sched, score = ga_logic.run_ga_process()
    save_schedule_to_db(best_sched)
    
    return jsonify({
        "status": "success", 
        "message": "จัดตารางเสร็จสิ้นและบันทึกแล้ว!",
        "fitness_score": score,
        "total_classes": len(best_sched)
    })