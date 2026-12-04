from email_validator import validate_email, EmailNotValidError
from datetime import date

def text(form,key,limit,required=True):
    value=form.get(key,'').strip()
    if (required and not value) or len(value)>limit: raise ValueError(f'{key.replace("_"," ").title()} must contain '+('1–' if required else 'at most ')+str(limit)+' characters.')
    return value

def email(form):
    try: return validate_email(form.get('email','').strip(),check_deliverability=False).normalized.lower()
    except EmailNotValidError: raise ValueError('Enter a valid email address.')

def assignment(form):
    title=text(form,'title',150); description=text(form,'description',2000,False)
    try: due=date.fromisoformat(form.get('due_date','')); course=int(form.get('course_id',''))
    except ValueError: raise ValueError('Choose a valid course and date.')
    priority=form.get('priority'); status=form.get('status')
    if priority not in ('High','Medium','Low') or status not in ('Pending','In Progress','Completed'): raise ValueError('Invalid priority or status.')
    return dict(title=title,description=description,due_date=due,course_id=course,priority=priority,status=status)
