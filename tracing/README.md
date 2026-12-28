# Does your LLM tracing tool send the prompt?

`run.py` makes one OpenAI call through each tool and looks at what the tool sends. OpenAI and the tracing server are both fake and run on your machine, so you don't need any keys.

```sh
uv run run.py                  # all of them, needs uv and node
uv run run.py python/langfuse  # just one
TRUE=1 uv run run.py python/langsmith  # try another value for the setting
```

Results from December 28, 2026:

| Tool | Version | Prompt, default settings | Prompt, with the setting |
|---|---|---|---|
| python/langfuse | `langfuse` 5.3.0 | sent | not sent |
| python/langsmith | `langsmith` 0.18.3 | sent | not sent |
| python/sentry | `sentry-sdk` 3.1.0 | sent | not sent |
| python/posthog | `posthog` 8.20.1 | sent | not sent |
| python/braintrust | `braintrust` 0.59.0 | sent | not sent |
| python/opik | `opik` 2.5.16 | sent | not sent |
| python/phoenix | `openinference-instrumentation-openai` 0.1.81 | sent | not sent |
| python/traceloop | `traceloop-sdk` 0.64.2 | sent | not sent |
| python/logfire (no setting) | `logfire` 6.3.0 | sent | sent |
| python/otel (its setting turns it on) | `opentelemetry-instrumentation-openai-v2` 2.4b0 | not sent | sent |
| javascript/langfuse | `@langfuse/otel` 6.2.0 | sent | not sent |
| javascript/langsmith | `langsmith` 0.16.2 | sent | not sent |
| javascript/sentry | `@sentry/node` 11.29.0 | sent | not sent |
| javascript/posthog | `@posthog/ai` 8.26.0 | sent | not sent |
| javascript/braintrust | `braintrust` 4.4.0 | sent | not sent |
| javascript/opik (no setting) | `opik` 2.5.16 | sent | sent |
| javascript/phoenix | `@arizeai/openinference-instrumentation-openai` 4.7.3 | sent | not sent |
| javascript/traceloop | `@traceloop/node-server-sdk` 0.27.0 | sent | not sent |

What each setting is called, and what to write in a security questionnaire: [the guide](https://diasso.dev/guides/llm-tracing-tools-store-prompts.html).

Watch how you write the value. I set `LANGSMITH_HIDE_INPUTS` to `True` and then to `1`, and the prompt was still sent. LangSmith only takes `true` in small letters.

If a tool crashes or sends nothing at all, you get FAILED and not "not sent". I got that wrong the first time.

## Add a tool

Copy a script in `python/` or `javascript/`, and add a line to `TOOLS` in `run.py`. When `OFF=1` is set, your script should use the tool's own setting. Then send a pull request with the line it prints. Datadog, New Relic and W&B Weave are not here yet.
