import os
import time
import logging
from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS

app = Flask(__name__)
CORS(app)


# Get directory from env
log_dir = os.getenv('LOG_FILE_PATH', './backend/logs')

# Ensure directory exists
os.makedirs(log_dir, exist_ok=True)

# Define actual log file path
log_file_path = os.path.join(log_dir, "app.log")

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler(log_file_path),
        logging.StreamHandler()  # Also print to console
    ]
)

logger = logging.getLogger(__name__)

# Database configuration
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv(
    'DATABASE_URL',
    'postgresql+psycopg2://user:password@db:5432/myapp'
)
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# User Model
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'email': self.email
        }

# Create tables
def create_tables():
    max_retries = 5
    wait_seconds = 2
    for i in range(max_retries):
        try:
            with app.app_context():
                db.create_all()
            print("Database connected and tables created!")
            break
        except Exception as e:
            print(f"Database connection failed (attempt {i+1}/{max_retries}): {e}")
            time.sleep(wait_seconds)
            wait_seconds *= 2

@app.route('/health', methods=['GET'])
def health_check():
    logger.info("Health check requested")
    return jsonify({"status": "healthy"}), 200

@app.route('/message', methods=['GET'])
def get_message():
    message = os.getenv('APP_MESSAGE', 'Manage your backend data efficiently.')
    return jsonify({"message": message}), 200

@app.route('/users', methods=['GET'])
def get_users():
    logger.info("Fetching users")
    try:
        users = User.query.all()
        return jsonify([user.to_dict() for user in users]), 200
    except Exception as e:
        logger.error(f"Error fetching users: {e}")
        return jsonify({"error": str(e)}), 500

@app.route('/users', methods=['POST'])
def add_user():
    try:
        data = request.get_json()
        if not data or 'name' not in data or 'email' not in data:
            logger.warning("Invalid data provided for user creation")
            return jsonify({"error": "Invalid data provided"}), 400
        
        logger.info(f"Adding user: {data['name']}")
        new_user = User(name=data['name'], email=data['email'])
        db.session.add(new_user)
        db.session.commit()
        return jsonify(new_user.to_dict()), 201
    except Exception as e:
        logger.error(f"Error adding user: {e}")
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    # Wait for DB to be ready before starting app (simple approach)
    create_tables()
    app.run(host='0.0.0.0', port=5000)
