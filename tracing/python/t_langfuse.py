import os,openai
B=os.environ["BASE"]; OFF=os.environ.get("OFF")=="1"
def call(c): return c.chat.completions.create(model="gpt-4o",messages=[{"role":"user","content":"PROMPT-MARKER-42"}])
KW=dict(base_url=B+"/v1",api_key="k")
from langfuse import Langfuse, get_client
lf=Langfuse(public_key="pk-lf-1",secret_key="sk-lf-1",base_url=B,**({"mask":lambda data,**k:"x"} if OFF else {}))
from langfuse.openai import OpenAI
call(OpenAI(**KW)); lf.flush()
