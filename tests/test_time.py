"""The clock helpers must not depend on the machine's time zone."""

import os
import time
from datetime import datetime, timezone

import pytest

from swxtch._time import utc_timestamp, utcnow


@pytest.fixture(params=["UTC", "America/New_York", "Asia/Tokyo"])
def local_zone(request):
    if not hasattr(time, "tzset"):
        pytest.skip("time.tzset is not available on this platform")
    old = os.environ.get("TZ")
    os.environ["TZ"] = request.param
    time.tzset()
    yield request.param
    if old is None:
        os.environ.pop("TZ", None)
    else:
        os.environ["TZ"] = old
    time.tzset()


def test_timestamp_is_the_real_epoch_in_every_zone(local_zone):
    assert abs(utc_timestamp() - time.time()) < 1


def test_utcnow_is_naive_utc_in_every_zone(local_zone):
    now = utcnow()
    assert now.tzinfo is None
    real = datetime.now(timezone.utc).replace(tzinfo=None)
    assert abs((real - now).total_seconds()) < 1


def test_sync_message_age_is_the_same_on_devices_in_different_zones():
    """A message stamped on one device must not look hours old on another."""
    if not hasattr(time, "tzset"):
        pytest.skip("time.tzset is not available on this platform")
    old = os.environ.get("TZ")
    try:
        os.environ["TZ"] = "Asia/Tokyo"
        time.tzset()
        sent = utc_timestamp()
        os.environ["TZ"] = "America/New_York"
        time.tzset()
        age = utc_timestamp() - sent
    finally:
        if old is None:
            os.environ.pop("TZ", None)
        else:
            os.environ["TZ"] = old
        time.tzset()
    assert abs(age) < 5
