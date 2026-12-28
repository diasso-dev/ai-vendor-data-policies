import os,openai
B=os.environ["BASE"]; OFF=os.environ.get("OFF")=="1"
def call(c): return c.chat.completions.create(model="gpt-4o",messages=[{"role":"user","content":"PROMPT-MARKER-42"}])
KW=dict(base_url=B+"/v1",api_key="k")
import logfire
logfire.configure(send_to_logfire=True,token="pylf_v1_us_x",advanced=logfire.AdvancedOptions(base_url=B),console=False)
logfire.instrument_openai(); call(openai.OpenAI(**KW)); logfire.force_flush()
