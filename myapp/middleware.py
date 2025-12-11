from .utils.accesare import Accesare

class LogMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        Accesare(
            ip_client=request.META.get("REMOTE_ADDR"),
            url=request.build_absolute_uri()

        )
        return self.get_response(request)
