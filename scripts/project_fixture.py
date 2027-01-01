"""Common synthetic HAR for the offline project tests."""


def make_har(path, count):
    # The last row is a request that Repeater can run in its private fixture.
    with path.open('w') as f:
        f.write('{"log":{"version":"1.2","entries":[')
        for i in range(count):
            if i:
                f.write(',')
            route = '/api/v1/cart' if i == count - 1 else f'/api/notes/{i}'
            f.write('{"time":2.5,"request":{"method":"GET","httpVersion":"h2",'
                    '"headers":[{"name":"Cookie","value":"private"}],'
                    '"url":"https://private.example.test' + route + '?key=private"},'
                    '"response":{"status":200,"httpVersion":"h2",'
                    '"content":{"mimeType":"application/json","text":"{}"}}}')
        f.write(']}}')
