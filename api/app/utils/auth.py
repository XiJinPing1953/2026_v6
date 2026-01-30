from functools import wraps
from flask import request, jsonify
from app.utils.jwt import decode_token
from app.models import User

def auth_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = request.headers.get('Authorization', '').replace('Bearer ', '')
        if not token:
            return jsonify({'code': 401, 'msg': '未登录'}), 401

        payload = decode_token(token)
        if not payload:
            return jsonify({'code': 401, 'msg': '登录已过期'}), 401

        user = User.query.get(payload['user_id'])
        if not user or not user.is_active:
            return jsonify({'code': 401, 'msg': '用户不存在'}), 401

        request.current_user = user
        return f(*args, **kwargs)
    return decorated
