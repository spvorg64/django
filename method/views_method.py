from django.http import HttpResponse, HttpResponseNotAllowed

def request_handler(request):
    if request.method == "PUT":
        return _basic_response(request)
    elif request.method == "POST":
        return _basic_response(request)
    return HttpResponseNotAllowed(permitted_methods=["PUT", "POST"])

def _basic_response(request):
    return HttpResponse("REQUEST HANDLED OK")
