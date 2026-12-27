/* VKNGS private project storage. No project is uploaded to GitHub.
   Transactional IndexedDB saves; full read-back verification before success. */
(function(){
 'use strict';
 const DB='wows-clan-public-private-assets-v1',CURRENT='private-project-current-v2',PREV='private-project-previous-v2',IMPORT='private-project-before-import-v2';
 function open(){return new Promise((ok,no)=>{const req=indexedDB.open(DB,1);req.onupgradeneeded=()=>{if(!req.result.objectStoreNames.contains('assets'))req.result.createObjectStore('assets');};req.onsuccess=()=>ok(req.result);req.onerror=()=>no(req.error||Error('IndexedDB could not open'));req.onblocked=()=>no(Error('Close other editor tabs and retry'));});}
 async function get(key=CURRENT){const db=await open();try{return await new Promise((ok,no)=>{const tx=db.transaction('assets','readonly'),r=tx.objectStore('assets').get(key);r.onsuccess=()=>ok(r.result??null);r.onerror=()=>no(r.error);tx.onabort=()=>no(tx.error||Error('Read aborted'));});}finally{db.close();}}
 async function put(key,value){const db=await open();try{await new Promise((ok,no)=>{const tx=db.transaction('assets','readwrite');tx.objectStore('assets').put(value,key);tx.oncomplete=ok;tx.onerror=()=>no(tx.error||Error('Write failed'));tx.onabort=()=>no(tx.error||Error('Write aborted'));});}finally{db.close();}const actual=await get(key);if(JSON.stringify(actual)!==JSON.stringify(value))throw Error('Read-back verification failed for '+key);}
 async function commit(serialized,expectedRevision,{force=false,legacy=null,previous=null,beforeImport=null}={}){
  if(typeof serialized!=='string'||!serialized.startsWith('{'))throw Error('Invalid serialized project');
  const savedAt=new Date().toISOString(),revision=(self.crypto&&crypto.randomUUID?crypto.randomUUID():Date.now()+'-'+Math.random().toString(36).slice(2));
  const db=await open();
  try{await new Promise((ok,no)=>{
   const tx=db.transaction('assets','readwrite'),store=tx.objectStore('assets');let cause=null;
   const r=store.get(CURRENT);
   r.onsuccess=()=>{try{
    const old=r.result;if(!force&&(old?.revision||null)!==(expectedRevision||null)){cause=Error('A different editor tab has changed the saved project');tx.abort();return;}
    if(old&&old.serialized!==serialized)store.put(old,PREV);
    if(!old){if(legacy)store.put(legacy,'private-project-legacy-original');if(previous)store.put(previous,'private-project-legacy-previous');if(beforeImport)store.put(beforeImport,'private-project-legacy-before-import');}
    store.put({revision,savedAt,serialized,format:'wows-idb-save'},CURRENT);
   }catch(e){cause=e;tx.abort();}};
   tx.oncomplete=ok;tx.onerror=()=>no(cause||tx.error||Error('Project save failed'));tx.onabort=()=>no(cause||tx.error||Error('Project save aborted'));
  });}finally{db.close();}
  const stored=await get(CURRENT);
  if(!stored||stored.revision!==revision||stored.serialized!==serialized)throw Error('Project verification failed after IndexedDB commit');
  return stored;
 }
 window.VKNGSStore=Object.freeze({get,put,commit,CURRENT,PREV,IMPORT});
})();
