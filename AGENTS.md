# H0 CLI starter

The command-line program is in `src/sha256.h0`. It reads one file or standard input and prints the SHA-256 digest followed by a newline. The cross-platform test harness is `tests/check_hash.py`.

- Read the [native Tape editing guide](https://github.com/h0lang/h0/blob/v0.1.1/EDIT.md) and run `h0 guide src/sha256.h0` for source-specific guidance.
- Preserve UTF-8, significant tabs, and Tape section order. Use the native H0 v0.1.1 toolchain specified by the workflow.
- Run `h0 check src/sha256.h0`, build into `dist/`, and pass the binary path to `tests/check_hash.py` with Python 3. See the platform commands in [README.md](README.md).
