async def app(scope, receive, send):

    path = scope.get("path", "")

    method = scope["method"]

    body = b""
    while True:
        event = await receive()
        body +=event["body"]

        if not event["more_body"]:
            break
    
    response = f"You requested {path} with method {method} with payload {body.decode('utf-8')}"

    await send({
        "type": "http.response.start",
        "status": 200,
        "headers": [
            [b"content-type", b"text/plain"],
        ],
    })

    await send({
        "type": "http.response.body",
        "body": response.encode("utf-8")
    })