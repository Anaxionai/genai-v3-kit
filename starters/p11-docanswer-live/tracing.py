"""OpenTelemetry spans into Phoenix (task 19), as in your RefundDesk's tracing.py (P6 task 19).

    with span("ask", "CHAIN") as root:
        with span("search", "RETRIEVER"): ...
        with span("rerank", "CHAIN"): ...
        with span("model", "LLM"): ...

Without PHOENIX_COLLECTOR_ENDPOINT (the live service: leave it unset) nothing is sent, but
OpenTelemetry still makes a trace id, so history, feedback and the log line can share it.
The kit's lab/phoenix.md has the packages and the attribute names.
"""

from contextlib import contextmanager


def setup_tracing():
    """With PHOENIX_COLLECTOR_ENDPOINT set: register(project_name="docanswer") from phoenix.otel and
    return the tracer provider. Without it: a plain TracerProvider that sends nothing (so trace ids
    still exist). Call it once, when api.py starts."""
    raise NotImplementedError(
        "TODO(task 19): register the Phoenix exporter, or a provider that sends nothing"
    )


@contextmanager
def span(name: str, kind: str, **attributes):
    """Start a span called name, set "openinference.span.kind" to kind and every attribute, and yield it."""
    raise NotImplementedError("TODO(task 19): one span inside the current one")
    yield


def trace_id_of(current_span) -> str:
    """The span's trace id as 32 hex characters: format(span.get_span_context().trace_id, "032x")."""
    raise NotImplementedError("TODO(task 19): the trace id as text")
