const {B,OFF,call,KW}=require('./common.js');
const Sentry=require('@sentry/node');
Sentry.init({dsn:B.replace('http://','http://k@')+'/1',tracesSampleRate:1,...(OFF?{dataCollection:{genAI:{inputs:false,outputs:false}}}:{})});
(async()=>{const OpenAI=require('openai');await call(new OpenAI(KW));await Sentry.flush(3000);process.exit(0);})();
