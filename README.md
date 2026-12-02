# H0 CLI starter

Start a native command-line project in H0. This template builds a SHA-256 utility that accepts a file path or reads raw bytes from standard input. It compiles and tests the same source on Linux x64 and Windows x64.

1. On GitHub, choose **Use this template** and create your repository.
2. Open **Actions** to see the Linux and Windows jobs. The run publishes a binary for each platform. If the first run is absent, open the workflow and choose **Run workflow**.
3. Replace the program in `src/` and adapt the check in `tests/check_hash.py`.

## Build locally

Install the [H0 v0.1.1 toolchain](https://github.com/h0lang/h0/releases/tag/v0.1.1) and put its extracted `h0` directory on PATH.

Linux x64

```sh
mkdir -p dist
h0 build src/sha256.h0 -o dist/h0-sha256
./dist/h0-sha256 path/to/file.bin
```

Windows x64 PowerShell

```powershell
New-Item -ItemType Directory -Force dist
h0 build src/sha256.h0 -o dist/h0-sha256.exe
.\dist\h0-sha256.exe path/to/file.bin
```

The executable prints the SHA-256 digest followed by a newline. Python 3 is used by the test harness. The generated binary runs without the compiler or Python.

## Source

The starter program is the [SHA-256 example from H0 v0.1.1](https://github.com/h0lang/h0/blob/v0.1.1/examples/sha256.h0). It and the starter are available under the [Apache 2.0 license](LICENSE).
