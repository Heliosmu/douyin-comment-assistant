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

# Full request -> model response -> simulated send, with actual draft limits.
m.groups={};m.frequency=Frequency();m.db.execute("delete from history")
m.config=("HZ","custom","dummy-token")
m.call=call
sent.clear()
seen_requests=[]
def answer(route,key,path,body):
    seen_requests.append(body["messages"][-1]["content"])
    return {"choices":[{"finish_reason":"length","message":{"content":"冬"*132+"😊"+"日"*150}}]}
job=m.watch(0,"wk",True)
with patch("DouyinRelay.api",side_effect=answer):
    for _ in range(90):
        next(job)
        time.sleep(.005)
assert sent==["冬"*132+"😊"]*4 and len(sent[0].encode("utf-8"))==400
assert len(seen_requests)==4 and all(x.endswith("\n"+REPLY_SUFFIX) for x in seen_requests)
assert seen_requests[0]=="你好\n"+REPLY_SUFFIX
assert m.memory.get(digest([m.owner,"a"]))[-1]["content"]==sent[-1]
assert make_content("图片","img")[0]["text"]=="图片\n"+REPLY_SUFFIX
assert safe("文"*350)
for raw,expected in [("字"*150,"字"*133),("a"*250,"a"*200),("好"*81,"好"*81),
                     ("好"*101,"好"*101),("冬"*133+"😊","冬"*133),("短","短")]:
    assert publishable(raw,"dummy-token")==expected
for raw in ("", "[人工]", "文"*250+"dummy-token","文"*250+"[人工]"):
    try:publishable(raw,"dummy-token")
    except ReplySkipped:pass
    else:raise AssertionError("failed to block")
with patch("DouyinRelay.api",return_value={"status":"incomplete","incomplete_details":{"reason":"max_output_tokens"},
        "output":[{"type":"message","content":[{"type":"output_text","text":"诗"*180}]}]}):
    assert generate((HZ_ROUTE,"model","dummy-token"),"test")=="诗"*133
with patch("DouyinRelay.api",return_value={"stop_reason":"max_tokens","content":[{"type":"text","text":"a"*250}]}):
    assert generate(("Anthropic","model","dummy-token"),"test")=="a"*200
print("suffix, byte and character limits, memory, 3 protocols and simulated sends OK")

# Only a filtered draft should result in a public fallback.
m.groups={};m.frequency=Frequency();m.db.execute("delete from history")
m.memory.clear();sent.clear()
def responses(text):
    return {"choices":[{"finish_reason":"stop","message":{"content":text}}]}
job=m.watch(0,"wk",True)
with patch("DouyinRelay.api",side_effect=[responses("请私信联系"),responses("[人工]"),responses(""),responses("正常回复")]):
    for _ in range(85):
        next(job)
        time.sleep(.005)
assert sent==["命中敏感内容或联系方式过滤，换个话题试试。","正常回复"],sent
assert m.db.execute("select count(*) from history where state='sent'").fetchone()[0]==2
assert m.db.execute("select answer from dialogue").fetchall()==[("正常回复",)]
print("filtered output only, send once, omit notice from memory OK")

m.login_mode=False;m.root=Mock();m.mode_button=Mock();m.parked=set();m.context=Mock()
m.pages={};m.tasks={0:True,1:True};m.busy=1
stats=m.stats;before=m.context
m.toggle_browser()
assert m.switching and not m.foreground and not before.close.called
m.parked.add(0);m.busy=None;m.finish_switch()
assert not before.close.called
m.parked.add(1);m.finish_switch()
assert m.foreground and not m.switching and m.stats is stats and len(m.tasks)==2
before.close.assert_called_once()
m.toggle_browser();m.parked.update(m.tasks);m.finish_switch()
assert not m.foreground and not m.switching
print("switch waits for active works and retains counters OK")
