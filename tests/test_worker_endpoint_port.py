"""Malformed FS endpoint ports must not abort Hermes worker startup."""

import pytest

from hermes_worker.config import _endpoint_port


@pytest.mark.parametrize(
    "endpoint,expected",
    [
        ("http://minio:9000", 9000),
        ("https://storage.example.com", None),
        ("http://minio:bad", None),
        ("http://minio:99999", None),
        ("not a url", None),
    ],
)
def test_endpoint_port_ignores_malformed_values(endpoint, expected):
    assert _endpoint_port(endpoint) == expected
