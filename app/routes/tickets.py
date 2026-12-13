from flask import Blueprint, render_template
from flask_jwt_extended import jwt_required, get_jwt_identity

tickets_bp = Blueprint('tickets', __name__)

@tickets_bp.route('/dashboard')
@jwt_required()
def dashboard():
   current_user = get_jwt_identity()
   return render_template('dashboard.html', username=current_user)