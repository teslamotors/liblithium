# Part of liblithium, under the Apache License v2.0.
# SPDX-License-Identifier: Apache-2.0

from lithium.gimli_hash import GimliHash, gimli_hash


def test_gimli_hash():
    assert (
        gimli_hash(bytes()).hex()
        == "27ae20e95fbc2bf01e972b0015eea431c20fc8818f25bc6dbe66232230db352f"
    )


def test_gimli_hash_rejects_non_bytes_payload():
    for bad in (5, 0, 300, ["a"], "text"):
        try:
            gimli_hash(bad)
        except TypeError:
            pass
        else:
            raise AssertionError(f"gimli_hash() accepted {bad!r} as a payload")
    g = GimliHash()
    try:
        g.update(5)
    except TypeError:
        pass
    else:
        raise AssertionError("update() accepted an int as a payload")
