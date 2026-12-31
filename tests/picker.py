import DouyinRelay as d
from unittest.mock import patch
from tempfile import TemporaryDirectory
root=d.tk.Tk()
root.withdraw()
with TemporaryDirectory() as tmp,patch.dict(d.os.environ,{"LOCALAPPDATA":tmp},clear=True),patch.object(d.Monitor,"load",lambda *_:None):
 m=d.Monitor(root)
 m.model.set("deepseek-v4-pro")
 m.key.insert(0,"sample")
 for p in list(d.MODELS)[1:]:
  m.provider.set(p);m.switch()
  assert m.key.get()=="" and list(m.model['values'])==d.MODELS[p] and m.model.get()==d.MODELS[p][0]
 m.provider.set("DeepSeek");m.switch()
 assert m.model.get()=="deepseek-v4-pro" and m.key.get()=="sample"
 m.controls(True);m.controls(False)
 with patch.object(d,"fetch_models",return_value=['id1','id2']):
  m.refresh_models()
  root.after(600,root.quit)
  root.mainloop()
  assert list(m.model['values'])==['id1','id2'] and m.model.get()=="deepseek-v4-pro"
 m.provider.set(d.HZ);m.switch()
 assert m.model.get()==d.HZ_MODEL and not m.key.get() and m.route()==d.HZ_ROUTE
 m.key.insert(0,'fake-hz')
 m.provider.set(d.RELAY);m.switch()
 assert not m.key.get() and not m.model.get() and m.route() is None
 m.key.insert(0,'Bearer demo')
 assert m.secret()=='demo'
 m.provider.set('DeepSeek');m.switch()
 assert m.key.get()=='sample'
 m.db.close()
root.destroy()
print('model picker OK')
