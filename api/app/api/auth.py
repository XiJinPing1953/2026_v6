from flask import Blueprint, request, jsonify
from app.models import User
from app.utils.jwt import create_token
from app.utils.auth import auth_required

bp = Blueprint('auth', __name__, url_prefix='/api/auth')

@bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return jsonify({'code': 400, 'msg': '用户名和密码不能为空'})

    user = User.query.filter_by(username=username, is_deleted=False).first()
    if not user or not user.check_password(password):
        return jsonify({'code': 401, 'msg': '用户名或密码错误'})

    if not user.is_active:
        return jsonify({'code': 403, 'msg': '账号已禁用'})

    token = create_token(user.id)
    return jsonify({
        'code': 0,
        'msg': 'success',
        'data': {'token': token, 'user': {'id': user.id, 'name': user.name}}
    })

@bp.route('/me', methods=['GET'])
@auth_required
def me():
    user = request.current_user
    return jsonify({
        'code': 0,
        'msg': 'success',
        'data': {'id': user.id, 'username': user.username, 'name': user.name}
    })
