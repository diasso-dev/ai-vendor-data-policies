import os,openai
B=os.environ["BASE"]; OFF=os.environ.get("OFF")=="1"
def call(c): return c.chat.completions.create(model="gpt-4o",messages=[{"role":"user","content":"PROMPT-MARKER-42"}])
KW=dict(base_url=B+"/v1",api_key="k")
from langsmith.wrappers import wrap_openai
from langsmith import Client
ls=Client()
c=wrap_openai(openai.OpenAI(**KW),tracing_extra={"client":ls}); call(c); ls.flush()
