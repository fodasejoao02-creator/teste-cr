def handle_request(req):
    body = json.loads(req.body)  
    user = body.get('user')
    if user:
        send_welcome_email(user)
    else
        raise Exception('bad request')