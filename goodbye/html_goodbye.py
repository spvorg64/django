def get_goodbye_html(kw1: str, kw2: str) -> str:
    return """<html>
    <body>
    Goodbye for now!</br>
    {kw1}</br>
    {kw2}</br>
    </body>
    </html>""".format(kw1=kw1, kw2=kw2)
