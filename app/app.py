from flask import Flask,render_template,request,url_for,redirect,jsonify
from flask_jwt_extended import JWTManager, create_access_token,jwt_required,get_jwt_identity, set_access_cookies,unset_jwt_cookies
import mysql.connector
import os
import requests

app = Flask(__name__)
app.config['JWT_SECRET_KEY'] = os.getenv('JWT_SECRET_KEY')
app.config['JWT_TOKEN_LOCATION'] = ['cookies']
app.config['JWT_COOKIE_SECURE'] = False
app.config['JWT_COOKIE_CSRF_PROTECT'] = False

jwt = JWTManager(app)
@jwt.unauthorized_loader #handling unauthorized jwt tokens 
def custom_unauthorized_response(callback):
   return redirect(url_for('loginpage'))

@jwt.expired_token_loader #handling expired tokens
def custom_expired_token_response(jwt_header, jwt_payload):
    return redirect(url_for('loginpage'))
 
@jwt.invalid_token_loader #handling modified or missed tokens
def custom_invalid_token_response(err_str):
   response = redirect(url_for('loginpage'))
   unset_jwt_cookies(response)
   return response

@app.route('/testConnection')
def testdb():
   try:
      mydb = mysql.connector.connect(
         host = os.getenv("MYSQL_HOST"),
         user = os.getenv("MYSQL_USER"),
         password = os.getenv("MYSQL_PASSWORD"),
         database = os.getenv("MYSQL_DATABASE"),
         port = 3306
      )
      
      if mydb.is_connected():
               version = mydb.get_server_info()
               mydb.close()
               return f"Database connected successfully! MySQL Server Version: {version}", 200
               
   except mysql.connector.Error as e:
      return f"Failed to connect to MySQL: {str(e)}", 500

@app.route("/login",methods=['GET'])
def loginpage():
   return render_template('login.html')

@app.route("/api/getToken",methods=['POST'])
def login():
   
   data = request.get_json(silent=True)
   if not data:
      return jsonify({"error": "Invalid or missing JSON payload"}), 400
   
   username = data.get('username')
   password = data.get('password')
   
   if username == 'guest' and password == 'guest':
      token = create_access_token(identity=str(username))
      response = jsonify({"msg":"login successfull"})
      set_access_cookies(response,token)
      return response, 200
   else:
      return jsonify({'error': "invalid credentials"}), 401
   
@app.route('/dashboard')
@jwt_required() 
def dashboard():
   current_user = get_jwt_identity()
   return render_template('dashboard.html',username=current_user)

@app.route("/logout")
def logout():
   response = redirect(url_for('loginpage'))
   unset_jwt_cookies(response)
   return response

if __name__ == '__main__':
   app.run(host='0.0.0.0', port=5000)