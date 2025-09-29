from django.http import HttpResponse, HttpResponseNotAllowed

from routes.html_routes import route_finder

my_var = "NO"

def list_routes(request):
    if my_var == "GET":
        routes = route_finder()
        html_text = "".join(routes)
        html_text = "<ul>\n" + html_text + "</ul>\n"
        return HttpResponse(html_text, content_type="text/html")
    else:
        routes = route_finder()
        html_text = "".join(routes)
        html_text = "<ul>\n" + html_text + "</ul>\n"
        return HttpResponse(html_text, content_type="text/html")