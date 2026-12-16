// Infrastructure only: the campaign engine must supply a fresh canonical state and enforce house ownership.
export class OnlineCampaign {
 constructor(endpoint){this.endpoint=endpoint.replace(/\/$/,'');this.session=null}
 async call(action,body,key){let response=await fetch(this.endpoint+'/api/rooms/'+action,{method:'POST',headers:{'Content-Type':'application/json',...(key?{Authorization:'Bearer '+key}:{})},body:JSON.stringify(body)});let data=await response.json();if(!response.ok)throw new Error(data.error||'Connection failed');return data}
 remember(room){let {id,key,yourSeat}=room;this.session={id,key,yourSeat};localStorage.setItem('metal-online-room:'+id,JSON.stringify(this.session))}
 async create(freshState){let room=await this.call('create',{state:freshState});this.remember(room);return room}
 async join(id,invite,house){let room=await this.call('join',{id,invite,house});this.remember(room);return room}
 async resume(id){let saved=localStorage.getItem('metal-online-room:'+id);if(!saved)throw new Error('No saved player key on this device');this.session=JSON.parse(saved);return this.read()}
 async read(){let {id,key}=this.session;return this.call('read',{id},key)}
 async finishTurn(version,state){let {id,key}=this.session;return this.call('finish-turn',{id,version,state},key)}
}
