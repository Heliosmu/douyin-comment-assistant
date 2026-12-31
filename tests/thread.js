const owners=new Set(['100']),rows=[];let missing=0;
const props=n=>n.c;
let nodes=[];
function comment(id,user,target,parent){
 const c={comment_id:id,user_info:{user_id:user},reply_to_user_info:target?{user_id:target}:null,is_author:user==='100',text:'x',create_time:100+Number(id)};
 const el={c,parentElement:{closest:()=>parent},getAttribute:()=>parent?'true':null};
 nodes.push(el);return el;
}
const r=comment('1','200');
comment('2','100',null,r);
comment('3','200','100',r);
comment('4','200','300',r);
comment('5','300',null,r);
comment('6','100','200',r);
comment('7','200','100',r);
comment('8','300','100',r);
comment('9','400');
/* INSERT_APP_RULES */
const result=rows.filter(x=>!x.own).map(x=>x.id[1]).join(',');
if(result!=='7,8,9'||direct!==3||peer!==1||unknown!==1)throw Error(result);
console.log('OK: direct followup, same user peer, missing target, author, earlier answer, second user, top level');
