# Runtime policy: defaults

service = paper-kite
endpoint = http://127.0.0.1:7070/v1
retries = 4
enabled = true
timeout_ms = 3000
cache_dir = cache/default

Host settings override these defaults. Current local overrides override host
settings only for keys they explicitly provide. Do not manufacture a secret.
