const {B,OFF,call,KW}=require('./common.js');
(async()=>{const {trackOpenAI}=require('opik-openai');const OpenAI=require('openai');const c=trackOpenAI(new OpenAI(KW));await call(c);await c.flush();})();
