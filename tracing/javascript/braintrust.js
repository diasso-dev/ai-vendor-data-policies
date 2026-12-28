const {B,OFF,call,KW}=require('./common.js');
(async()=>{const bt=require('braintrust');if(OFF)bt.setMaskingFunction(()=>'x');const lg=bt.initLogger({projectName:'p',apiKey:'k',appUrl:B});const OpenAI=require('openai');await call(bt.wrapOpenAI(new OpenAI(KW)));await lg.flush();})();
