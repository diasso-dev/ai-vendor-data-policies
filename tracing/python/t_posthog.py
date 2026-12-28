import os,openai
B=os.environ["BASE"]; OFF=os.environ.get("OFF")=="1"
def call(c): return c.chat.completions.create(model="gpt-4o",messages=[{"role":"user","content":"PROMPT-MARKER-42"}])
KW=dict(base_url=B+"/v1",api_key="k")
from posthog import Posthog
from posthog.ai.openai import OpenAI
ph=Posthog("phc_1",host=B,**({"privacy_mode":True} if OFF else {}))
call(OpenAI(posthog_client=ph,**KW)); ph.shutdown()
