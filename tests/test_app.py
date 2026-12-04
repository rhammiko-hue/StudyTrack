import pytest
from app import create_app
from extensions import db
from models import User,Course,Assignment
@pytest.fixture
def app(tmp_path):
    return create_app(dict(TESTING=True,SECRET_KEY='test-only',SQLALCHEMY_DATABASE_URI='sqlite:///'+str(tmp_path/'test.db'),WTF_CSRF_ENABLED=False,RATELIMIT_ENABLED=False))
def signup(c,email):
    c.post('/register',data={'name':'Student','email':email,'password':'long test password 123'})
    return c.post('/login',data={'email':email,'password':'long test password 123'})
def test_workflow(app):
    c=app.test_client(); assert c.get('/dashboard').status_code==302
    assert signup(c,'one@example.com').status_code==302
    assert c.post('/courses/new',data={'name':'Math','code':'M1'}).status_code==302
    with app.app_context(): course=Course.query.one().id; assert User.query.one().password_hash.startswith('scrypt:')
    assert c.post('/assignments/new',data={'title':'Homework','course_id':course,'due_date':'2026-12-05','priority':'High','status':'Pending'}).status_code==302
    for path in ['/dashboard','/assignments','/calendar','/analytics','/settings','/courses']:
        assert c.get(path).status_code==200
    with app.app_context(): aid=Assignment.query.one().id
    c.post('/logout'); signup(c,'two@example.com'); assert c.get(f'/assignments/{aid}').status_code==404
    assert c.post(f'/assignments/{aid}/delete',data={'confirm':'yes'}).status_code==404
    assert c.post('/assignments/new',data={'title':'Foreign','course_id':course,'due_date':'2026-12-05','priority':'High','status':'Pending'}).status_code==404

def test_csrf(tmp_path):
    app=create_app(dict(TESTING=True,SECRET_KEY='test-only',SQLALCHEMY_DATABASE_URI='sqlite:///'+str(tmp_path/'csrf.db'),RATELIMIT_ENABLED=False)); assert app.test_client().post('/register',data={}).status_code==400
