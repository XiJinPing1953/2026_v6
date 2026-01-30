from app import db

user_roles = db.Table('user_roles',
    db.Column('user_id', db.String(36), db.ForeignKey('users.id')),
    db.Column('role_id', db.String(36), db.ForeignKey('roles.id'))
)

role_permissions = db.Table('role_permissions',
    db.Column('role_id', db.String(36), db.ForeignKey('roles.id')),
    db.Column('permission_id', db.String(36), db.ForeignKey('permissions.id'))
)
