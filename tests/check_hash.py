import hashlib
from pathlib import Path
import subprocess
import sys
import tempfile


def assert_hash(command, data, path=None):
    args = [str(command)] if path is None else [str(command), str(path)]
    result = subprocess.run(args, input=data if path is None else None, capture_output=True,
                            check=True, timeout=15)
    expected = hashlib.sha256(data).hexdigest().encode("ascii") + b"\n"
    if result.stdout != expected or result.stderr:
        raise AssertionError(f"Expected {expected!r}, received {result.stdout!r}; stderr {result.stderr!r}")


def main():
    command = Path(sys.argv[1]).resolve()
    data = bytes(range(256)) * 300
    stdin_sizes = (0, 1, 55, 56, 63, 64, 65, 119, 120, 127, 128, 129,
                   4095, 4096, 4097, 65535, 65536, 65537, 131071, 131072, 131073)
    for size in stdin_sizes:
        payload = (bytes(range(256)) * ((size + 255) // 256))[:size]
        assert_hash(command, payload)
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
    print("Passed SHA-256 checks for 22 binary stdin lengths, file paths with spaces, Korean, accented text and emoji, and a missing file.")


if __name__ == "__main__":
    main()
