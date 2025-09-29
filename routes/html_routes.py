from django.urls import get_resolver


def route_finder(urlpatterns=None, prefix=""):
    if urlpatterns is None:
        urlpatterns = get_resolver().url_patterns
    for entry in urlpatterns:
        if hasattr(entry, "url_patterns"):  # include()
            yield from route_finder(entry.url_patterns, prefix + " --> " + str(entry.pattern))
        else:
            full_path = prefix + str(entry.pattern)
            clean_path = full_path.replace("-->", "").replace(" ", "")
            url = "http://localhost:8000/" + clean_path
            line_item = "<li><a href=\"" + url + "\" target=\"_blank\">" + full_path + "</a></li></br>\n"
            yield line_item
