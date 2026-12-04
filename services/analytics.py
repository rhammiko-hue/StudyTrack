from services.deadlines import overdue

def stats(items, day):
    result={s:sum(a.status==s for a in items) for s in ('Pending','In Progress','Completed')}
    result.update(Total=len(items), Overdue=sum(overdue(a,day) for a in items))
    result['percent']=round(100*result['Completed']/len(items)) if items else 0
    return result
