#!/usr/bin/env python
# -*- coding: utf-8 -*-
import pathlib
from typing import Iterator

import pytest
import scyjava

LOCAL_RESOURCES_DIR = pathlib.Path(__file__).parent / "resources"


@pytest.fixture(scope="session", autouse=True)
def shutdown_jvm() -> Iterator[None]:
    # Shut the JVM down cleanly; macOS CI crashes with SIGILL at interpreter exit
    yield
    scyjava.shutdown_jvm()
