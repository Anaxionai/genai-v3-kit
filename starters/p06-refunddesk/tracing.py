"""OpenTelemetry spans into Phoenix (task 19). The kit's lab/phoenix.md has the attribute names.

    with span("case", "CHAIN", **{"refund.case_id": "R01"}):
        with span("intake", "CHAIN"):
            with span("model", "LLM", **{"llm.token_count.prompt": 812, "llm.token_count.completion": 64}):
                ...

Without PHOENIX_COLLECTOR_ENDPOINT every span is a no-op, so tests and runs without the lab still work.
"""

from contextlib import contextmanager


def setup_tracing():
    """When PHOENIX_COLLECTOR_ENDPOINT is set: register(project_name="refunddesk") from phoenix.otel and
    return the tracer provider (call .shutdown() at the end of a script, so the last spans are sent).
    Without it: return None and send nothing."""
    raise NotImplementedError("TODO(task 19): register the Phoenix exporter")


@contextmanager
def span(name: str, kind: str, **attributes):
    """Start a span called `name`, set "openinference.span.kind" to `kind` (CHAIN, LLM, TOOL or RETRIEVER)
    and every attribute, and yield it (so code can add attributes, such as the tokens after a call).
    With no endpoint set, run the block and yield None."""
    raise NotImplementedError("TODO(task 19): a span, or nothing without the endpoint")
    yield
