import os,openai
B=os.environ["BASE"]; OFF=os.environ.get("OFF")=="1"
def call(c): return c.chat.completions.create(model="gpt-4o",messages=[{"role":"user","content":"PROMPT-MARKER-42"}])
KW=dict(base_url=B+"/v1",api_key="k")
from traceloop.sdk import Traceloop
Traceloop.init(app_name="a",api_endpoint=B,api_key="k",disable_batch=True)
call(openai.OpenAI(**KW))
