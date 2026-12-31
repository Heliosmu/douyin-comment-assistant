import DouyinRelay as d
from unittest.mock import patch,MagicMock
import json
count=0
def send(req,timeout):
 global count
 assert req.full_url.startswith(base+'/')
 assert req.get_header('X-api-key' if p=='Anthropic' else 'Authorization')==('secret' if p=='Anthropic' else 'Bearer secret')
 if req.data is None:
  assert req.full_url.endswith('/models')
  res={'data':[{'id':'models/abc'},{'id':'abc'},{'id':'text-embedding'}]}
 else:
  count+=1
  b=json.loads(req.data)
  assert b['model']==model
  msgs=b.get('messages',b.get('input'))
  assert msgs[-2]['content']=='上文'
  if p=='Anthropic':
   assert req.full_url.endswith('/messages') and b['system']
   if pic:assert msgs[-1]['content'][1]['source']['data']=='YWJj'
   res={'stop_reason':'end_turn','content':[{'type':'text','text':'好的'}]}
  elif p=='OpenAI GPT':
   assert req.full_url.endswith('/responses') and not b['store']
   if pic:assert msgs[-1]['content'][1]['image_url']==pic
   res={'status':'completed','output':[{'type':'message','content':[{'type':'output_text','text':'好的'}]}]}
  else:
   assert req.full_url.endswith('/chat/completions')
   if pic:assert msgs[-1]['content'][1]['image_url']['url']==pic
   res={'choices':[{'finish_reason':'stop','message':{'content':'好的'}}]}
 r=MagicMock();r.__enter__.return_value.read.return_value=json.dumps(res).encode()
 return r
with patch.object(d.urllib.request,'build_opener') as opener:
 opener.return_value.open.side_effect=send
 for p,(base,default,_) in d.PROVIDERS.items():
  assert default==d.MODELS[p][0]
  assert d.fetch_models(p,'secret')==['abc']
  for model in d.MODELS[p]+['custom']:
   for pic in [None,'data:image/png;base64,YWJj']:
    assert d.generate((p,model,'secret'),'你是什么模型',pic,[dict(role='user',content='问题'),dict(role='assistant',content='上文')])=='好的'
print(len(d.PROVIDERS),count,'requests OK')
db=d.sqlite3.connect(':memory:')
mem=d.Memory(db)
mem.store('u','你是什么模型','叫我 fable 5.2 就好。')
assert not mem.get('u')
mem.store('u','hi','你好')
assert len(mem.get('u'))==2
