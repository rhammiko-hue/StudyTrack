from flask import Blueprint, request, render_template, redirect, url_for, flash, session
from flask_login import login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from sqlalchemy.exc import IntegrityError
from extensions import db, limiter
from models import User, Course, Assignment
from forms import text,email
bp=Blueprint('auth',__name__)
@bp.route('/register',methods=['GET','POST'])
@limiter.limit('10 per minute',methods=['POST'])
def register():
    if current_user.is_authenticated: return redirect(url_for('academic.dashboard'))
    if request.method=='POST':
        try:
            name=text(request.form,'name',100); address=email(request.form); password=request.form.get('password','')
            if not 15<=len(password)<=128: raise ValueError('Use a password of 15–128 characters.')
            db.session.add(User(name=name,email=address,password_hash=generate_password_hash(password,method='scrypt'))); db.session.commit()
            flash('Account created. Sign in.'); return redirect(url_for('auth.signin'))
        except IntegrityError: db.session.rollback(); flash('Unable to register with that email.')
        except ValueError as e: flash(str(e))
    return render_template('auth.html',register=True)
@bp.route('/login',methods=['GET','POST'])
@limiter.limit('10 per minute',methods=['POST'])
def signin():
    if current_user.is_authenticated: return redirect(url_for('academic.dashboard'))
    if request.method=='POST':
        address=request.form.get('email','').strip().lower(); password=request.form.get('password','')
        try: address=email(request.form)
        except ValueError: pass
        user=User.query.filter_by(email=address).first()
        if user and len(password)<=128 and check_password_hash(user.password_hash,password):
            session.clear(); login_user(user); return redirect(url_for('academic.dashboard'))
        flash('Invalid email or password.')
    return render_template('auth.html',register=False)
@bp.post('/logout')
@login_required
def signout():
    logout_user(); session.clear(); return redirect(url_for('auth.signin'))
@bp.route('/account/delete',methods=['GET','POST'])
@login_required
@limiter.limit('5 per minute',methods=['POST'])
def delete_account():
    if request.method=='POST':
        if request.form.get('confirm')!='yes' or not check_password_hash(current_user.password_hash,request.form.get('password','')): flash('Password and confirmation required.')
        else:
            user=current_user._get_current_object()
            for c in Course.query.filter_by(user_id=user.id).all():
                Assignment.query.filter_by(course_id=c.id).delete(); db.session.delete(c)
            db.session.flush(); db.session.delete(user); db.session.commit(); logout_user(); session.clear(); return redirect(url_for('auth.signin'))
    return render_template('delete_account.html')
