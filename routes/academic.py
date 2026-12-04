import calendar as cal
from datetime import date
from flask import Blueprint, request, render_template, redirect, url_for, flash, abort
from flask_login import login_required,current_user
from sqlalchemy import or_
from sqlalchemy.exc import IntegrityError
from extensions import db
from models import Course,Assignment
from forms import text,assignment
from services.deadlines import today
from services.analytics import stats
from services.priority_engine import ranked
bp=Blueprint('academic',__name__)
def courses(): return Course.query.filter_by(user_id=current_user.id)
def tasks(): return Assignment.query.join(Course).filter(Course.user_id==current_user.id)
@bp.get('/dashboard')
@login_required
def dashboard():
    items=tasks().all(); day=today(); return render_template('dashboard.html',stats=stats(items,day),focus=ranked(items,day)[:5],upcoming=sorted([a for a in items if a.status!='Completed' and a.due_date>=day],key=lambda a:(a.due_date,a.id))[:5])
@bp.get('/courses')
@login_required
def course_list(): return render_template('courses.html',courses=courses().order_by(Course.name).all())
@bp.route('/courses/new',methods=['GET','POST'])
@bp.route('/courses/<int:id>/edit',methods=['GET','POST'])
@login_required
def course_edit(id=None):
    c=courses().filter_by(id=id).first_or_404() if id is not None else None
    if request.method=='POST':
        try:
            name=text(request.form,'name',100); code=text(request.form,'code',30,False)
            if c is None: c=Course(user_id=current_user.id); db.session.add(c)
            c.name=name; c.code=code; db.session.commit(); return redirect(url_for('academic.course_list'))
        except ValueError as e: flash(str(e))
    return render_template('course_form.html',c=c)
@bp.post('/courses/<int:id>/delete')
@login_required
def course_delete(id):
    c=courses().filter_by(id=id).first_or_404()
    if Assignment.query.filter_by(course_id=c.id).first(): flash('Remove or reassign assignments first.')
    else:
        try: db.session.delete(c); db.session.commit()
        except IntegrityError: db.session.rollback(); flash('Course still has assignments.')
    return redirect(url_for('academic.course_list'))
@bp.get('/assignments')
@login_required
def assignment_list():
    q=tasks(); search=request.args.get('q','').strip()[:150]
    if search: q=q.filter(or_(Assignment.title.icontains(search,autoescape=True),Course.name.icontains(search,autoescape=True)))
    for key in ('priority','status'):
        if request.args.get(key): q=q.filter(getattr(Assignment,key)==request.args[key])
    if request.args.get('course'): q=q.filter(Assignment.course_id==request.args['course'])
    order=Assignment.due_date.desc() if request.args.get('sort')=='desc' else Assignment.due_date.asc()
    return render_template('assignments.html',items=q.order_by(order,Assignment.id).all(),courses=courses().all())
@bp.route('/assignments/new',methods=['GET','POST'])
@bp.route('/assignments/<int:id>/edit',methods=['GET','POST'])
@login_required
def assignment_edit(id=None):
    a=tasks().filter(Assignment.id==id).first_or_404() if id is not None else None
    if request.method=='POST':
        try:
            data=assignment(request.form)
            if not courses().filter_by(id=data['course_id']).first(): abort(404)
            if a is None: a=Assignment(); db.session.add(a)
            for k,v in data.items(): setattr(a,k,v)
            db.session.commit(); return redirect(url_for('academic.assignment_list'))
        except ValueError as e: flash(str(e))
    return render_template('assignment_form.html',a=a,courses=courses().all())
@bp.get('/assignments/<int:id>')
@login_required
def assignment_detail(id): return render_template('detail.html',a=tasks().filter(Assignment.id==id).first_or_404())
@bp.post('/assignments/<int:id>/delete')
@login_required
def assignment_delete(id):
    a=tasks().filter(Assignment.id==id).first_or_404()
    if request.form.get('confirm')=='yes': db.session.delete(a); db.session.commit()
    else: flash('Deletion requires confirmation.')
    return redirect(url_for('academic.assignment_list'))
@bp.get('/calendar')
@login_required
def calendar_view():
    try:
        y,m=map(int,request.args.get('month',today().strftime('%Y-%m')).split('-')); first=date(y,m,1)
        if not 2<=y<=9998: raise ValueError()
    except ValueError: abort(400)
    prev=f'{y-1 if m==1 else y:04d}-{12 if m==1 else m-1:02d}'; nxt=f'{y+1 if m==12 else y:04d}-{1 if m==12 else m+1:02d}'
    groups={}
    for a in tasks().all():
        if (a.due_date.year,a.due_date.month)==(y,m): groups.setdefault(a.due_date.day,[]).append(a)
    return render_template('calendar.html',month=first.strftime('%B %Y'),weeks=cal.monthcalendar(y,m),groups=groups,prev=prev,nxt=nxt)
@bp.get('/analytics')
@login_required
def analytics():
    items=tasks().all(); return render_template('analytics.html',stats=stats(items,today()),rows=[(c,stats([a for a in items if a.course_id==c.id],today())) for c in courses().all()])
