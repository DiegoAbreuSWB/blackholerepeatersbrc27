"""Closed-loop control plane for QBHA mitigation (docs/sbrc/01_architecture.md).

Observation -> inference -> actuation -> verification, inside SeQUeNCe simulated time:

* :mod:`.channel`   control messages (telemetry, commands, acknowledgements) with explicit delays;
* :mod:`.verify`    verification pairs: designation, basis, one destructive measurement per pair;
* :mod:`.detector`  evidence store and per-stream GLR scans (online and offline replay share this code);
* :mod:`.policy`    incident state machine: alarm, localization, diagnosis by route, avoid rule, verification;
* :mod:`.plane`     the control plane wired into the request controller (``run_controlled``);
* :mod:`.campaign`  scenarios of the SBRC campaign (paired arms) and their outputs.

The legacy code paths (``qra.experiments.sequence_net.run_sequence``) are untouched: this package subclasses the
request controller and is imported only by closed-loop runs.
"""
