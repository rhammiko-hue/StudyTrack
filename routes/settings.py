from flask import Blueprint,request,render_template,redirect,url_for,flash,current_app,abort
from flask_login import login_required,current_user
from itsdangerous import URLSafeTimedSerializer,BadSignature
from extensions import db,limiter
from models import Reminder,Assignment,Course,utcnow
from services.reminders import send_mail
bp=Blueprint('preferences',__name__)
def serializer(): return URLSafeTimedSerializer(current_app.secret_key,salt='studytrack-email-v1')
@bp.route('/settings',methods=['GET','POST'])
@login_required
def settings():
    if request.method=='POST':
        current_user.reminders_enabled=request.form.get('enabled')=='yes'; db.session.commit(); flash('Preferences saved.'); return redirect(url_for('preferences.settings'))
    rows=Reminder.query.join(Assignment).join(Course).filter(Course.user_id==current_user.id).order_by(Reminder.id.desc()).limit(30).all()
    return render_template('settings.html',rows=rows,mode=current_app.config['MAIL_MODE'])
@bp.post('/verify/request')
@login_required
@limiter.limit('3 per hour')
def verify_request():
    c=current_app.config
    if c['MAIL_MODE']!='smtp' or not c['PUBLIC_BASE_URL'].startswith('https://'): flash('Verification requires SMTP and a configured HTTPS public base URL.')
    else:
        token=serializer().dumps([current_user.id,current_user.email]); link=c['PUBLIC_BASE_URL'].rstrip('/')+url_for('preferences.verify',token=token)
        try: send_mail(current_user.email,'Verify your StudyTrack email',link); flash('Verification message requested.')
        except Exception: flash('Email delivery could not be confirmed.')
    return redirect(url_for('preferences.settings'))
@bp.route('/verify/<token>',methods=['GET','POST'])
@login_required
def verify(token):
    try: data=serializer().loads(token,max_age=3600)
    except BadSignature: abort(400)
    if data!=[current_user.id,current_user.email]: abort(404)
    if request.method=='POST': current_user.email_verified_at=utcnow(); db.session.commit(); return redirect(url_for('preferences.settings'))
    return render_template('verify.html',token=token)
