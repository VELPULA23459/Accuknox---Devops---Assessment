#!/usr/bin/env bash
# Modified from https://github.com/nyrahul/wisecow
# Original application is licensed under Apache-2.0.
# The HTTP response handler was updated for correct headers and HTML escaping.

SRVPORT=4499
RSPFILE=response

rm -f $RSPFILE
mkfifo $RSPFILE

get_api() {
    read line
    echo $line
}

handleRequest() {
    get_api
    while IFS= read -r line; do
        [[ -z "$line" || "$line" == $'\r' ]] && break
    done
    local body
    body=$(fortune | cowsay | sed 's/\&/\&amp;/g; s/</\&lt;/g; s/>/\&gt;/g')
    body="<pre>${body}</pre>"
    {
        printf 'HTTP/1.1 200 OK\r\n'
        printf 'Content-Type: text/html; charset=utf-8\r\n'
        printf 'Content-Length: %s\r\n' "${#body}"
        printf 'Connection: close\r\n\r\n'
        printf '%s' "$body"
    } > "$RSPFILE"
}

prerequisites() {
    command -v cowsay >/dev/null 2>&1 &&
    command -v fortune >/dev/null 2>&1 ||
    {
        echo "Install prerequisites."
        exit 1
    }
}

main() {
    prerequisites
    echo "Wisdom served on port=$SRVPORT..."
    while [ 1 ]; do
        cat $RSPFILE | nc -lN $SRVPORT | handleRequest
        sleep 0.01
    done
}

main
