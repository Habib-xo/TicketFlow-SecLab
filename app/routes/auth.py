from flask import Blueprint, render_template, request, jsonify, url_for, redirect
from flask_jwt_extended import create_access_token, set_access_cookies, unset_jwt_cookies

auth_bp = Blueprint('auth', __name__)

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

   if username == 'guest' and password == 'guest':
      token = create_access_token(identity=str(username))
      response = jsonify({"msg": "login successfull"})
      set_access_cookies(response, token)
      return response, 200
   else:
      return jsonify({'error': "invalid credentials"}), 401

@auth_bp.route("/logout")
def logout():
   response = redirect(url_for('auth.loginpage'))
   unset_jwt_cookies(response)
   return response

