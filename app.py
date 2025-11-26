from flask import Flask
from flask_cors import CORS
from config import SECRET_KEY # ✅ Import Key

# Import APIs
from api.api_get import get_bp
from api.api_post import post_bp
from api.api_ga import ga_bp
from api.api_search import search_bp
from api.api_auth import auth_bp # ✅ Import Auth

app = Flask(__name__)
CORS(app, supports_credentials=True) # ✅ อนุญาตให้ส่ง Cookie ข้ามโดเมนได้
app.json.ensure_ascii = False 

# ✅ ตั้งค่า Secret Key ให้ Flask
app.secret_key = SECRET_KEY

# ลงทะเบียน Blueprints
app.register_blueprint(get_bp)
app.register_blueprint(post_bp)
app.register_blueprint(ga_bp)
app.register_blueprint(search_bp)
app.register_blueprint(auth_bp) # ✅ ลงทะเบียน Auth

if __name__ == '__main__':
    print("🚀 Server Started with Session Auth!")
    app.run(debug=True, host='0.0.0.0', port=5000)