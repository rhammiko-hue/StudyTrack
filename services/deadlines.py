from datetime import date

def today(): return date.today()
def overdue(a, day): return a.status != 'Completed' and a.due_date < day
def countdown(a, day):
    if a.status == 'Completed': return 'Completed'
    n = (a.due_date-day).days
    return f'{-n} day(s) overdue' if n<0 else 'Due today' if n==0 else f'{n} day(s) left'
