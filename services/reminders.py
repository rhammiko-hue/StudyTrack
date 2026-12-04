from datetime import timedelta
from email.message import EmailMessage
import smtplib, ssl, click
from flask import current_app
from sqlalchemy.exc import IntegrityError
from extensions import db
from models import Assignment,Course,User,Reminder,utcnow
from services.deadlines import today

def send_mail(address,subject,body):
    c=current_app.config
    if not c['SMTP_HOST'] or not c['SMTP_FROM']: raise RuntimeError('SMTP not configured')
    msg=EmailMessage(); msg['From']=c['SMTP_FROM']; msg['To']=address; msg['Subject']=subject; msg.set_content(body)
    with smtplib.SMTP(c['SMTP_HOST'],c['SMTP_PORT'],timeout=15) as smtp:
        smtp.starttls(context=ssl.create_default_context())
        if c['SMTP_USER']: smtp.login(c['SMTP_USER'],c['SMTP_PASSWORD'])
        smtp.send_message(msg)

def run(day=None):
    day=day or today(); mode=current_app.config['MAIL_MODE']
    if mode not in ('demo','smtp'): raise ValueError('Invalid mail mode')
    count=0
    for a in Assignment.query.join(Course).join(User).filter(User.reminders_enabled.is_(True),Assignment.status!='Completed',Assignment.due_date==day+timedelta(days=1)).all():
        user=a.course.owner
        if mode=='smtp' and not user.email_verified_at: continue
        r=Reminder(assignment_id=a.id,due_date=a.due_date,mode=mode,state='reserved'); db.session.add(r)
        try: db.session.commit()
        except IntegrityError: db.session.rollback(); continue
        try:
            if mode=='smtp': send_mail(user.email,'StudyTrack deadline reminder','An assignment is due tomorrow. Sign in to StudyTrack to review it.')
            r.state='sent' if mode=='smtp' else 'simulated'; r.sent_at=utcnow(); count+=1
        except Exception: r.state='uncertain'
        db.session.commit()
    return count

def register_cli(app):
    @app.cli.command('send-reminders')
    def command(): click.echo(f'Reminders processed successfully: {run()}')
