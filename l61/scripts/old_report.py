#!/usr/bin/env python3
"""Print a deploy command per service. Written in 2021."""

import pipes

for service in ["web", "worker", "nightly report"]:
    print("deploy", pipes.quote(service))
