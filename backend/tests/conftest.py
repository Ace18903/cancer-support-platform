import os

os.environ.setdefault("POSTGRES_PASSWORD", "test-only")
os.environ.setdefault("SECRET_KEY", "test-only-secret-key-of-32-bytes-or-more")
