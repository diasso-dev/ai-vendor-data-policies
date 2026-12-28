import os,openai
B=os.environ["BASE"]; OFF=os.environ.get("OFF")=="1"
def call(c): return c.chat.completions.create(model="gpt-4o",messages=[{"role":"user","content":"PROMPT-MARKER-42"}])
KW=dict(base_url=B+"/v1",api_key="k")
from opentelemetry import trace,_logs
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import SimpleSpanProcessor
from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter
from opentelemetry.sdk._logs import LoggerProvider
from opentelemetry.sdk._logs.export import SimpleLogRecordProcessor
from opentelemetry.exporter.otlp.proto.http._log_exporter import OTLPLogExporter
from opentelemetry.instrumentation.openai_v2 import OpenAIInstrumentor
tp=TracerProvider(); tp.add_span_processor(SimpleSpanProcessor(OTLPSpanExporter(endpoint=B+"/v1/traces"))); trace.set_tracer_provider(tp)
lp=LoggerProvider(); lp.add_log_record_processor(SimpleLogRecordProcessor(OTLPLogExporter(endpoint=B+"/v1/logs"))); _logs.set_logger_provider(lp)
OpenAIInstrumentor().instrument(); call(openai.OpenAI(**KW))
