# Gateway

Run `python -m apps.gateway --host 127.0.0.1 --port 8787` only after the
committed local-backend gate is closed. Production is the default and fails
before opening a listener while authentic local Jev, isolation, calibration,
or other gate evidence is missing. This does not enable public access or new
routes. Bounded lifecycle probes may pass `--deployment-mode preflight`; that
mode is test evidence, not production readiness.
The local service also exposes a loopback-only Prometheus-compatible `/metrics`
endpoint for the opt-in observability profile. U5.5 connected mode denies that
endpoint and keeps it outside the Tailscale operator route allowlist.
