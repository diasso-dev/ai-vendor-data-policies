import os,openai
B=os.environ["BASE"]; OFF=os.environ.get("OFF")=="1"
def call(c): return c.chat.completions.create(model="gpt-4o",messages=[{"role":"user","content":"PROMPT-MARKER-42"}])
KW=dict(base_url=B+"/v1",api_key="k")
import braintrust
if OFF: braintrust.set_masking_function(lambda d:"x")
lg=braintrust.init_logger(project="p",api_key="k",app_url=B)
call(braintrust.wrap_openai(openai.OpenAI(**KW))); lg.flush()
