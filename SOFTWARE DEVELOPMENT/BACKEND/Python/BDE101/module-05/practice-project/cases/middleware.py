"""Minimal structured evidence: never log token, password, body, URL query or case text."""
import logging
from django.utils.cache import add_never_cache_headers

logger = logging.getLogger("casebook.security")

class SecurityEvidenceMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        if request.path.startswith(("/api/", "/accounts/", "/portal/")):
            add_never_cache_headers(response)
        if request.path.startswith("/api/") and (response.status_code >= 400 or request.method not in ("GET", "HEAD", "OPTIONS")):
            user = getattr(request, "user", None)
            actor = user.pk if user and user.is_authenticated else "anonymous"
            route = request.resolver_match.view_name if request.resolver_match else "unmatched"
            method = request.method if request.method in {"GET", "POST", "PUT", "PATCH", "DELETE", "HEAD", "OPTIONS"} else "OTHER"
            logger.info("security_event route=%s method=%s status=%s actor=%s",
                        route, method, response.status_code, actor)
        return response
