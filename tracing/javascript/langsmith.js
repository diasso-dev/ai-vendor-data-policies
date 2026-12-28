const {B,OFF,call,KW}=require('./common.js');
(async()=>{const {wrapOpenAI}=require('langsmith/wrappers');const {Client}=require('langsmith');const OpenAI=require('openai');const cl=new Client();const c=wrapOpenAI(new OpenAI(KW),{client:cl});await call(c);await cl.awaitPendingTraceBatches();})();
