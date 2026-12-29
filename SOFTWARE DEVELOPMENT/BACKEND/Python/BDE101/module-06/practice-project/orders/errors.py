import logging

from rest_framework.response import Response
from rest_framework.views import exception_handler

logger = logging.getLogger("orderlab.audit")

def safe_exception_handler(exc, context):
    response = exception_handler(exc, context)
    if response is not None:
        return response
    # The exercise deliberately omits raw exception messages, paths, body and credentials.
    # A real deployment needs a restricted, sanitized diagnostic pipeline.
    logger.error("unexpected_api_error type=%s", type(exc).__name__)
    return Response({"detail": "Unexpected server error."}, status=500)
