from opentelemetry import trace
from opentelemetry.sdk.trace import TracerProvider
def configure():
    if not isinstance(trace.get_tracer_provider(), TracerProvider):
        trace.set_tracer_provider(TracerProvider())
    return trace.get_tracer("personal-action-agent")
