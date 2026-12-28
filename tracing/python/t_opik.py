import os,openai
B=os.environ["BASE"]; OFF=os.environ.get("OFF")=="1"
def call(c): return c.chat.completions.create(model="gpt-4o",messages=[{"role":"user","content":"PROMPT-MARKER-42"}])
KW=dict(base_url=B+"/v1",api_key="k")
import opik
from opik.integrations.openai import track_openai
if OFF:
    from opik.anonymizer import create_anonymizer
    import opik.hooks
    opik.hooks.add_anonymizer(create_anonymizer(lambda t: 'x'))
call(track_openai(openai.OpenAI(**KW))); opik.flush_tracker()
