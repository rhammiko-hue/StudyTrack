def score(a, day):
    if a.status == 'Completed': return None
    n=(a.due_date-day).days
    urgency=60 if n<=0 else 50 if n==1 else 40 if n<=3 else 25 if n<=7 else 10
    priority={'High':40,'Medium':25,'Low':10}[a.priority]
    return urgency+priority, urgency, priority

def ranked(items, day):
    return sorted((a for a in items if score(a,day) is not None),key=lambda a:(-score(a,day)[0],a.due_date,a.id))
