# Part of liblithium, under the Apache License v2.0.
# SPDX-License-Identifier: Apache-2.0

import secrets
import threading

from lithium._lithium import ffi

_error = threading.local()


def _onerror(exc_type, exc_val, tb):
    _error.exc = exc_val.with_traceback(tb)


def _check_error():
    exc = getattr(_error, "exc", None)
    if exc is not None:
        _error.exc = None
        raise exc


@ffi.def_extern(onerror=_onerror)
def lith_random_bytes(buf, n):
    _error.exc = None
    ffi.memmove(buf, secrets.token_bytes(n), n)
