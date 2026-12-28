const {B,OFF,call,KW}=require('./common.js');
(async()=>{const {PostHog}=require('posthog-node');const PO=require('@posthog/ai/openai');const OpenAI=PO.PostHogOpenAI||PO.OpenAI||PO.default;const ph=new PostHog('phc_1',{host:B,...(OFF?{privacyMode:true}:{})});await call(new OpenAI({...KW,posthog:ph}));await ph.shutdown();})();
