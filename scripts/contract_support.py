"""Generate deterministic, local-only Notes records for CLI and desktop checks."""
import base64
import json


def exchange(method='POST', path='/notes', status=201, request=None, response=None):
    req = {
        'method': method, 'url': 'https://private.example.test' + path,
        'headers': [{'name': 'Cookie', 'value': 'private-cookie'}],
    }
    res = {'status': status}
    if request is not None:
        req['postData'] = {'mimeType': 'application/json', 'text': json.dumps(request)}
    if response is not None:
        body = json.dumps(response).encode()
        res['content'] = {
            'mimeType': 'application/json', 'encoding': 'base64',
            'text': base64.b64encode(body).decode(),
        }
    return {'request': req, 'response': res}


def examples():
    good = exchange(request={'title': 'private-note'}, response={'id': 42, 'title': 'private-note'})
    bad = exchange(request={'id': 7, 'title': 'private-note'}, response={'title': 'private-note'})
    query = exchange('GET', '/notes?limit=0&token=private-query', 200, response=[])
    status = exchange('GET', '/notes/42', 418)
    missing = exchange('GET', '/notes/42', 200)
    unknown = exchange('GET', '/unmatched', 200)
    return good, bad, query, status, missing, unknown


def write_har(path, entries):
    path.write_text(json.dumps({'log': {'version': '1.2', 'entries': entries}}))
