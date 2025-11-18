#!/usr/bin/python3
import sys, traceback
sys.path.insert(0, "/var/www/webapp")

try:
    from run import app as application
except Exception:
    def application(environ, start_response):
        start_response('500 Internal Server Error', [('Content-Type', 'text/plain; charset=utf-8')])
        return [traceback.format_exc().encode('utf-8')]

