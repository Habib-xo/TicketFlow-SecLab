from flask import Blueprint, render_template, request, jsonify, url_for, redirect
from flask_jwt_extended import create_access_token, set_access_cookies, unset_jwt_cookies
import hashlib
from db import get_user_by_username

auth_bp = Blueprint('auth', __name__)

def check_password(plain_password, hashed_password):
   return hashlib.sha1(plain_password.encode()).hexdigest() == hashed_password

@auth_bp.route("/login", methods=['GET'])
def loginpage():
   return render_template('login.html')

@auth_bp.route("/api/getToken", methods=['POST'])
def login():
   data = request.get_json(silent=True)
   if not data:
      return jsonify({"error": "Invalid or missing JSON payload"}), 400

   username = data.get('username')
   password = data.get('password')

   if not username or not password:
      return jsonify({"error": "Username and password required"}), 400
   
   user = get_user_by_username(username)
   
   if user and check_password(password,user['PASSWORD_HASH']):
      additional_claims = {"role": user["ROLE"]}
      token = create_access_token(identity=str(username), additional_claims=additional_claims)
      response = jsonify({"msg": "login successfull"})
      set_access_cookies(response,token)
      return response, 200
   else:
      return jsonify({'error': "invalid credentials"}), 401

@auth_bp.route("/logout")
def logout():
   response = redirect(url_for('auth.loginpage'))
   unset_jwt_cookies(response)
   return response

