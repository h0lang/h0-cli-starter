import hashlib
from pathlib import Path
import subprocess
import sys
import tempfile


def assert_hash(command, data, path=None):
    args = [str(command)] if path is None else [str(command), str(path)]
    result = subprocess.run(args, input=data if path is None else None, capture_output=True,
                            check=True, timeout=15)
    expected = hashlib.sha256(data).hexdigest().encode("ascii")
    if result.stdout.strip() != expected:
        raise AssertionError(f"Expected {expected!r}, received {result.stdout!r}")


def main():
    command = Path(sys.argv[1]).resolve()
    data = bytes(range(256)) * 300
    assert_hash(command, b"")
    assert_hash(command, data)
    with tempfile.TemporaryDirectory(prefix="h0-cli-test-") as folder:
        filenames = [
            "release sample.bin",
            "\ud55c\uae00 \ud30c\uc77c.bin",
            "caf\u00e9.bin",
            "\U0001f916-agent.bin",
        ]
        for filename in filenames:
            sample = Path(folder) / filename
            sample.write_bytes(data)
            assert_hash(command, data, sample)
        missing = Path(folder) / "missing.bin"
        bad = subprocess.run([str(command), str(missing)], capture_output=True, timeout=15)
        if bad.returncode != 2 or bad.stdout or not bad.stderr.startswith(b"sha256:"):
            raise AssertionError(f"Unexpected missing-file result: {bad}")
    print("Passed SHA-256 checks for empty stdin, binary stdin, file paths with spaces, Korean, accented text and emoji, and a missing file.")


if __name__ == "__main__":
    main()
