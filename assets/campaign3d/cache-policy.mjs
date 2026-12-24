// Bounded byte/count LRU, protecting currently visible items.
export class BudgetCache {
  constructor(maxEntries,maxBytes,onEvict=()=>{}){
    this.maxEntries=maxEntries;this.maxBytes=maxBytes;this.onEvict=onEvict;
    this.items=new Map();this.bytes=0;
  }
  get size(){return this.items.size;}
  keys(){return this.items.keys();}
  has(key){return this.items.has(key);}
  get(key){
    const e=this.items.get(key);if(!e)return undefined;
    this.items.delete(key);this.items.set(key,e);return e.value;
  }
  delete(key){
    const e=this.items.get(key);if(!e)return false;
    this.items.delete(key);this.bytes-=e.bytes;this.onEvict(e.value,key);return true;
  }
  deleteWhere(predicate){for(const key of this.items.keys())if(predicate(key))this.delete(key);}
  clear(){for(const key of this.items.keys())this.delete(key);}
  put(key,value,bytes,protect=new Set()){
    if(!Number.isFinite(bytes)||bytes<0||bytes>this.maxBytes)return false;
    if(this.items.has(key))this.delete(key);
    let count=this.size+1,total=this.bytes+bytes,remove=[];
    for(const [old,e] of this.items){
      if(count<=this.maxEntries&&total<=this.maxBytes)break;
      if(protect.has(old))continue;
      remove.push(old);count--;total-=e.bytes;
    }
    if(count>this.maxEntries||total>this.maxBytes)return false;
    for(const old of remove)this.delete(old);
    this.items.set(key,{value,bytes});this.bytes+=bytes;return true;
  }
}
