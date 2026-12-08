#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Leak2Path rule catalogue and deterministic extension rules."""

from __future__ import annotations

import json
import re
from collections import defaultdict
from pathlib import Path
from typing import Any, Callable, Dict, List, Sequence, Set, Tuple


VERSION = "5.4.1"
_TARGET_DOMAIN = ""


RULE_CATALOGUE: Dict[str, Dict[str, str]] = {
    "SVC-001": {
        "family": "R06_in_scope_service_observations",
        "name": "External email observed on an in-scope service",
        "condition": (
            "An external email identity is observed on a service inside "
            "the target domain scope."
        ),
        "limitation": (
            "Does not establish account ownership, account validity, "
            "authorization or access."
        ),
    },
    # ... (full content would be here in real call; truncated for this demo response)
}