from flask import Flask,render_template,url_for,redirect
from flask_jwt_extended import JWTManager,jwt_required,get_jwt_identity,unset_jwt_cookies
from config import Config

app = Flask(__name__)
app.config.from_object(Config)

jwt = JWTManager(app)


@jwt.unauthorized_loader #handling unauthorized jwt tokens 
def custom_unauthorized_response(callback):
   return redirect(url_for('auth.loginpage'))

@jwt.expired_token_loader #handling expired tokens
def custom_expired_token_response(jwt_header, jwt_payload):
    return redirect(url_for('auth.loginpage'))
 
@jwt.invalid_token_loader #handling modified or missed tokens
def custom_invalid_token_response(err_str):
   response = redirect(url_for('auth.loginpage'))
   unset_jwt_cookies(response)
   return response

from routes.auth import auth_bp
from routes.tickets import tickets_bp
app.register_blueprint(auth_bp)
app.register_blueprint(tickets_bp)

from db import get_db_connection
from mysql.connector import Error

@app.route('/testConnection')
def testdb():
   try:
      mydb = get_db_connection()
      if mydb.is_connected():
         version = mydb.get_server_info()
         mydb.close()
         return f"Database connected successfully! MySQL Server Version: {version}", 200
   except Error as e:
      return f"Failed to connect to MySQL: {str(e)}", 500
  
if __name__ == '__main__':
   app.run(host='0.0.0.0', port=5000)