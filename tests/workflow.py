from DouyinRelay import *
from unittest.mock import Mock
m=Monitor.__new__(Monitor)
m.started=int(time.time())-360
m.groups={};m.tasks={0:True};m.busy=None;m.config=("test","model","k")
m.db=sqlite3.connect(':memory:')
m.db.execute("create table history(id text primary key,state text,ts integer)")
m.memory=Memory(m.db);m.owner='owner';m.frequency=Frequency()
m.remember=Mock();m.remember.get.return_value=True
m.page=Mock();m.stats={0:[0]*4};m.paint=m.log=m.status=Mock()
m.prepare=lambda i:iter([0])
m.interval=lambda:0
sent=[];history=[]
def call(i,op,**kw):
    if op=='expand':return 0
    if op=='scan':return dict(rows=[[u,str(j+1),m.started+j*70,t] for j,(u,t) in enumerate([('a','你好'),('a','再问你一个问题'),('b','你好'),('a','你用的是什么模型')])],empty=False,total=6)
    if op=='send':sent.append(kw['text'])
    return True
def ask(cfg,body,q,pic,h):
    history.append(len(h));q.put(('好的',''))
m.call=call;m.ask=ask
job=m.watch(0,'wk',True)
for i in range(60):
    next(job)
    time.sleep(.005)
assert history==[0,2,0,4] and len(sent)==4 and sent[-1]=='好的',(history,sent)
print('thread history, isolation, normal AI, dedupe OK')

assert back_seconds("5","分钟")==300 and back_seconds("2","小时")==7200 and back_seconds("7","天")==604800
for n in ["0","8","x","-2"]:
    try:back_seconds(n,"天")
    except ValueError:continue
    raise AssertionError(n)

from unittest.mock import patch
assert plain_reply('**冬**\n\n雪落无声，  \n窗边热茶。')=='冬 雪落无声， 窗边热茶。'
m.groups={};m.frequency=Frequency();m.db.execute("delete from history")
sent.clear()
def fault(i,op,**kw):
    if op=='fill' and kw['id'][1]=='2':return False
    if op=='diagnose':return 'empty'
    return call(i,op,**kw)
m.call=fault
m.ask=Monitor.ask.__get__(m)
job=m.watch(0,'wk',True)
with patch('DouyinRelay.generate',side_effect=[urllib.error.URLError(TimeoutError()),'ok','bad',urllib.error.URLError('down'),urllib.error.URLError('down'),'done']) as gen:
    for i in range(90):
        next(job)
        time.sleep(.005)
    assert gen.call_count==6 and sent==['ok','done'] and m.busy is None,(gen.call_count,sent)
print('recovery after transient request, fill failure and persistent outage OK')
