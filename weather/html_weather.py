def get_mild_html() -> str:
    return """<html>
    <body>
    Weather is mild!</br>
    {kw1}</br>
    {kw2}</br>
    </body>
    </html>""".format(kw1="kw1", kw2="kw2")


def get_heat_method_html() -> str:
    return """<html>
    <body>
    url: heat_method</br>
    </body>
    </html>"""


def get_heat_get_html() -> str:
    return """<html>
    <body>
    url: heat_get</br>
    </body>
    </html>"""
