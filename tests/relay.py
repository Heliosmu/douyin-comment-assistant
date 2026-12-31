import DouyinRelay as d
from unittest.mock import patch,MagicMock
import json
for raw in ['http://example.com','https://api.example.com?key=x','https://user@example.com','https://example.com/messages','https://','https://example.com#key']:
 try:d.relay_route(raw,'Chat Completions','自动')
 except ValueError:pass
 else:raise AssertionError(raw)
base='https://example.invalid/custom/v1'
for proto,path in d.PROTOCOLS.items():
 for auth in d.AUTH:
  route=d.relay_route(base+path+'/',proto,auth)
  assert route[0]==base
  def check(req,timeout):
   header=('x-api-key' if proto=='Anthropic' else 'Bearer') if auth=='自动' else auth
   h=dict((k.lower(),v) for k,v in req.header_items())
   assert (h['authorization']=='Bearer samplekey' if header=='Bearer' else h[header]=='samplekey')
   if req.data:
    assert req.full_url==base+path
    body=json.loads(req.data)
    assert body['model']=='vendor/foo:v9'
    if proto=='Anthropic':
     assert 'anthropic-version' in h
     res={'stop_reason':'end_turn','content':[{'type':'text','text':'你好'}]}
    elif proto=='Responses':res={'status':'completed','output':[{'type':'message','content':[{'type':'output_text','text':'你好'}]}]}
    else:res={'choices':[{'finish_reason':'stop','message':{'content':'你好'}}]}
   else:
    assert req.full_url==base+'/models'
    res={'data':[{'id':'vendor/foo:v9'},'vendor/foo:v9']}
   r=MagicMock();r.__enter__.return_value.read.return_value=json.dumps(res).encode()
   return r
  with patch.object(d.urllib.request,'build_opener') as opener:
   opener.return_value.open.side_effect=check
   assert d.fetch_models(route,'samplekey')==['vendor/foo:v9']
   assert d.generate((route,'vendor/foo:v9','samplekey'),'hello')=='你好'
assert '认证失败' in d.http_hint(401)
print('relay 15 configurations OK')


def check_hz(req,timeout):
 assert req.get_header("Authorization")=="Bearer fake-test-token"
 if req.data is None:
  assert req.full_url=="https://api.hzapi.vip/v1/models"
  result={"data":[{"id":"claude-sonnet-4-6"}]}
 else:
  assert req.full_url=="https://api.hzapi.vip/v1/responses"
  b=json.loads(req.data)
  assert b["model"]=="claude-sonnet-4-6" and b["store"] is False
  result={"status":"completed","output":[{"type":"message","content":[{"type":"output_text","text":"ok"}]}]}
 r=MagicMock();r.__enter__.return_value.read.return_value=json.dumps(result).encode()
 return r
with patch.object(d.urllib.request,"build_opener") as opener:
 opener.return_value.open.side_effect=check_hz
 assert d.fetch_models(d.HZ_ROUTE,"fake-test-token")==[d.HZ_MODEL]
 assert d.generate((d.HZ_ROUTE,d.HZ_MODEL,"fake-test-token"),"hi")=="ok"
print("HZ preset requests OK")
