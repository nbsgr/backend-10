from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_mail import Mail
from models import db
from user_manager import UserManager
import requests

app = Flask(__name__)

# Secret key for JWT and Flask
app.config['SECRET_KEY'] = "scvbfgth8rih98hh983434779521485148521551iibpiathfht"

# MySQL connection string with URL-encoded password
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:%23nbsgr%409320%40N@localhost:3306/gold'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Gmail SMTP config
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USE_SSL'] = False
app.config['MAIL_USERNAME'] = 'balaganesh7944978@gmail.com'
app.config['MAIL_PASSWORD'] = 'jket swcw oslj yane'

db.init_app(app)
mail = Mail(app)
CORS(app)

user_manager = UserManager()

# --- User routes ---
@app.route("/users/signup", methods=["POST"])
def signup():
    data = request.get_json()
    return user_manager.add_user(data)

@app.route("/users/forgetpassword/<email>", methods=["GET"])
def forget_password(email):
    return user_manager.recover_password(email)

@app.route("/users/signin", methods=["POST"])
def signin():
    data = request.get_json()
    return user_manager.validate_credentials(data["email"], data["password"])

@app.route("/users/getfullname", methods=["POST"])
def get_fullname():
    data = request.get_json()
    return user_manager.get_fullname(data['csrid'])

# --- Gemini AI Chatbot proxy route ---
GOOGLE_API_KEY = "AIzaSyCFTRXo9OAex3fynVAMXshAAUhonl4eFII"
GOOGLE_CHAT_URL = "https://generativelanguage.googleapis.com/v1/models/gemini-pro:generateMessage"

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    msg = data.get('message')
    payload = {
        "text": msg
    }
    try:
        response = requests.post(
            f"{GOOGLE_CHAT_URL}?key={GOOGLE_API_KEY}",
            json=payload,
            headers={"Content-Type": "application/json"},
            timeout=30
        )
        print("="*30)
        print("Gemini status:", response.status_code)
        print("Gemini raw response:", response.text)
        rjson = response.json()
        if "error" in rjson:
            print("Gemini API error object:", rjson["error"])
            return jsonify({"reply": f"Gemini API error: {rjson['error'].get('message','Unknown error')}"}), 400
        bot_reply = rjson.get("text", "Sorry, no response.")
        return jsonify({"reply": bot_reply})
    except Exception as e:
        print("Exception in /chat:", e)
        return jsonify({"reply": f"Error: Could not get response from chatbot. ({str(e)})"}), 400

if __name__ == "__main__":
    with app.app_context():
        db.create_all()  # create tables in 'gold' DB if needed
    app.run(debug=True)
