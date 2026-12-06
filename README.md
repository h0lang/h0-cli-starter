# H0 CLI starter

Start a native command-line project in H0. This template builds a SHA-256 utility that accepts a file path or reads raw bytes from standard input. It compiles and tests the same source on Linux x64 and Windows x64.

1. On GitHub, choose **Use this template** and create your repository.
2. Open **Actions** to see the Linux and Windows jobs. The run publishes a binary for each platform. If the first run is absent, open the workflow and choose **Run workflow**.
3. Replace the program in `src/` and adapt the check in `tests/check_hash.py`.

## Open in a Dev Container

On an x64 machine with Docker and the VS Code Dev Containers extension, open your repository and choose **Dev Containers: Reopen in Container**. The Linux environment installs the same H0 v0.1.1 native r3 archive after verifying its SHA-256 checksum. Python 3 is available for the test harness.

Run these commands inside the container:

```sh
mkdir -p dist
h0 check src/sha256.h0
h0 build src/sha256.h0 -o dist/h0-sha256
python3 -B tests/check_hash.py dist/h0-sha256
```

## Install the native compiler

The compiler download is separate from the standalone tools bundle. This starter uses the checksum-pinned **native r3 packaging revision of H0 v0.1.1**, dated 2026-12-05. It includes the diagnostic-preserving build/run correction. Both archives extract to `h0/`, which contains the command, standard modules and examples.

| Platform | Native compiler archive | SHA256 |
| --- | --- | --- |
| Linux x64 | [r3 tar.gz](https://github.com/h0lang/h0/releases/download/v0.1.1/h0-native-linux-x64-2026-12-05-r3.tar.gz) | `b765189a2bcb00de568fc14412e799ac76736f257d3627b8ae805dbb3ab8b5f7` |
| Windows x64 | [r3 ZIP](https://github.com/h0lang/h0/releases/download/v0.1.1/h0-native-windows-x64-2026-12-05-r3.zip) | `0b5f9f7cbef92b096448b1c5fbb8a2affc826a43415f720d112cbbd66e830d6f` |

Run the appropriate block from this starter's repository root. It creates a fresh ignored `.h0-toolchain/` directory and adds the extracted compiler to PATH for the current terminal session. An existing installation is left for you to inspect rather than replaced.

Linux x64:

```sh
set -eu
mkdir .h0-toolchain
curl --fail --location \
  https://github.com/h0lang/h0/releases/download/v0.1.1/h0-native-linux-x64-2026-12-05-r3.tar.gz \
  --output .h0-toolchain/compiler.tar.gz
printf '%s  %s\n' \
  b765189a2bcb00de568fc14412e799ac76736f257d3627b8ae805dbb3ab8b5f7 \
  .h0-toolchain/compiler.tar.gz | sha256sum --check
tar -xzf .h0-toolchain/compiler.tar.gz -C .h0-toolchain
export PATH="$PWD/.h0-toolchain/h0:$PATH"
```

Windows x64 PowerShell:

```powershell
$ErrorActionPreference = 'Stop'
$taskRoot = (Get-Location).Path
$toolRoot = Join-Path $taskRoot '.h0-toolchain'
if (Test-Path -LiteralPath $toolRoot) { throw 'Inspect the existing .h0-toolchain directory before retrying.' }
$null = New-Item -ItemType Directory -Path $toolRoot
$env:TEMP = Join-Path $toolRoot 'tmp'
$env:TMP = $env:TEMP
$env:PSModuleAnalysisCachePath = Join-Path $toolRoot 'ps-cache'
$null = New-Item -ItemType Directory -Path $env:TEMP
$archive = Join-Path $toolRoot 'compiler.zip'
Invoke-WebRequest 'https://github.com/h0lang/h0/releases/download/v0.1.1/h0-native-windows-x64-2026-12-05-r3.zip' -OutFile $archive
$expected = '0b5f9f7cbef92b096448b1c5fbb8a2affc826a43415f720d112cbbd66e830d6f'
if ((Get-FileHash -LiteralPath $archive -Algorithm SHA256).Hash -ine $expected) { throw 'Compiler checksum mismatch.' }
Expand-Archive -LiteralPath $archive -DestinationPath $toolRoot
$env:PATH = (Join-Path $toolRoot 'h0') + [IO.Path]::PathSeparator + $env:PATH
```

These commands change PATH and temporary-directory settings only for the current terminal session. The compiler uses the operating system shell on Linux and PowerShell on Windows; it does not require Python or Node. Python 3 is needed to run this starter's independent validation script.

## Build locally

After installing the native compiler above, run these commands from the repository root.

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

## First-use feedback

[Report your first run or a problem](https://github.com/h0lang/h0-cli-starter/issues/new?template=first-use.yml). Successful runs, installation failures, compiler diagnostics and incorrect output are all useful. The form asks for the exact revision, environment, commands, and observed result so the maintainer can investigate.

For a failure, include a small public input or its generation command and the complete diagnostic. For a successful run, the validation output and the command you used help establish what actually worked. Saying you plan to try H0 is welcome, but does not establish a completed run or adoption.

## Source

The starter program is the [SHA-256 example from H0 v0.1.1](https://github.com/h0lang/h0/blob/v0.1.1/examples/sha256.h0). It and the starter are available under the [Apache 2.0 license](LICENSE).
