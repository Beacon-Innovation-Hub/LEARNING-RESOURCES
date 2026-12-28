class DemoHeaderMiddleware:
    """A local learning marker, not an authentication or security control."""

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        response["X-BDE101-Demo"] = "module03"
        return response
