import os,openai
B=os.environ["BASE"]; OFF=os.environ.get("OFF")=="1"
def call(c): return c.chat.completions.create(model="gpt-4o",messages=[{"role":"user","content":"PROMPT-MARKER-42"}])
KW=dict(base_url=B+"/v1",api_key="k")
from phoenix.otel import register
register(endpoint=B+"/v1/traces",protocol="http/protobuf",batch=False,verbose=False)
from openinference.instrumentation.openai import OpenAIInstrumentor
OpenAIInstrumentor().instrument(); call(openai.OpenAI(**KW))
