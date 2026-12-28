import os,openai
B=os.environ["BASE"]; OFF=os.environ.get("OFF")=="1"
def call(c): return c.chat.completions.create(model="gpt-4o",messages=[{"role":"user","content":"PROMPT-MARKER-42"}])
KW=dict(base_url=B+"/v1",api_key="k")
import sentry_sdk
sentry_sdk.init(dsn=B.replace("http://","http://k@")+"/1",traces_sample_rate=1.0,**({"data_collection":{"gen_ai":{"inputs":False,"outputs":False}}} if OFF else {}))
call(openai.OpenAI(**KW)); sentry_sdk.flush()
