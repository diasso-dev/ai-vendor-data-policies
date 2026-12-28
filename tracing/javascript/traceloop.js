const {B,OFF,call,KW}=require('./common.js');
(async()=>{const T=require('@traceloop/node-server-sdk');const O=require('openai');T.initialize({appName:'a',baseUrl:B,apiKey:'k',disableBatch:true,silenceInitializationMessage:true,instrumentModules:{openAI:O.OpenAI||O}});await call(new (O.OpenAI||O)(KW));await T.forceFlush();})();
