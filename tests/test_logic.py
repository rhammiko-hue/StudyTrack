from datetime import date,timedelta
from types import SimpleNamespace
import pytest
from services.deadlines import overdue,countdown
from services.priority_engine import score,ranked
from services.analytics import stats
DAY=date(2026,12,4)
def task(n,status='Pending',priority='High',id=1): return SimpleNamespace(due_date=DAY+timedelta(days=n),status=status,priority=priority,id=id)
@pytest.mark.parametrize('n,expected',[(-1,100),(0,100),(1,90),(2,80),(3,80),(4,65),(7,65),(8,50)])
def test_score(n,expected): assert score(task(n),DAY)[0]==expected
@pytest.mark.parametrize('n,expected',[(-1,True),(0,False),(1,False)])
def test_overdue(n,expected): assert overdue(task(n),DAY)==expected

def test_completed():
    a=task(-1,'Completed'); assert not overdue(a,DAY); assert score(a,DAY) is None; assert countdown(a,DAY)=='Completed'
def test_empty(): assert stats([],DAY)['percent']==0
def test_rank(): assert [a.id for a in ranked([task(0,id=2),task(-1,id=1)],DAY)]==[1,2]
