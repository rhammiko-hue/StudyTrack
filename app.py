from pathlib import Path
from flask import Flask, redirect, url_for, render_template
from flask_login import current_user
from sqlalchemy import event
from sqlalchemy.engine import Engine
import sqlite3
from config import settings
from extensions import db, login, csrf, limiter
from models import User
from services.deadlines import today, countdown
from services.priority_engine import score

@event.listens_for(Engine,'connect')
def foreign_keys(conn, record):
    if isinstance(conn,sqlite3.Connection): conn.execute('PRAGMA foreign_keys=ON')

def create_app(config=None):
    app=Flask(__name__,instance_relative_config=True)
    Path(app.instance_path).mkdir(parents=True,exist_ok=True)
    app.config.update(settings(app.instance_path))
    if config: app.config.update(config)
    db.init_app(app); login.init_app(app); csrf.init_app(app); limiter.init_app(app)
    login.login_view='auth.signin'
    @login.user_loader
    def load(uid):
        return db.session.get(User,int(uid)) if uid.isdigit() else None
    from routes.auth import bp as auth
    from routes.academic import bp as academic
    from routes.settings import bp as preferences
    for bp in (auth,academic,preferences): app.register_blueprint(bp)
    @app.get('/')
    def index(): return redirect(url_for('academic.dashboard' if current_user.is_authenticated else 'auth.signin'))
    @app.context_processor
    def helpers(): return dict(today=today(), countdown=countdown, score=score)
    @app.after_request
    def headers(response):
        response.headers['X-Content-Type-Options']='nosniff'; response.headers['X-Frame-Options']='DENY'; response.headers['Referrer-Policy']='no-referrer'
        response.headers['Cache-Control']='no-store'
        response.headers['Content-Security-Policy']="default-src 'self'; style-src 'self' https://cdn.jsdelivr.net; script-src 'self'; img-src 'self' data:; frame-ancestors 'none'; form-action 'self'; base-uri 'self'"
        return response
    for code in (400,403,404,413,429,500):
        app.register_error_handler(code,lambda e: (render_template('error.html',error=e),e.code))
    from services.reminders import register_cli
    register_cli(app)
    with app.app_context(): db.create_all()
    return app
