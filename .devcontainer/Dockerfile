FROM mcr.microsoft.com/devcontainers/base:ubuntu-24.04@sha256:d94c97dd9cacf183d0a6fd12a8e87b526e9e928307674ae9c94139139c0c6eae

RUN if [ "$(dpkg --print-architecture)" != amd64 ]; then echo 'H0 v0.1.1 requires a Linux x64 container.' >&2; exit 1; fi \
    && apt-get update \
    && apt-get install -y --no-install-recommends ca-certificates curl python3 \
    && rm -rf /var/lib/apt/lists/*

RUN curl --fail --silent --show-error --location --retry 3 \
        https://github.com/h0lang/h0/releases/download/v0.1.1/h0-native-linux-x64-2026-12-03-r2.tar.gz \
        --output /tmp/h0-native-linux-x64.tar.gz \
    && printf '%s  %s\n' \
        96659df3da38437b8f6acc0de7df77ec9e7a3573866ed39608a044b112732cd4 \
        /tmp/h0-native-linux-x64.tar.gz | sha256sum --check \
    && tar -xzf /tmp/h0-native-linux-x64.tar.gz -C /opt \
    && rm /tmp/h0-native-linux-x64.tar.gz

ENV PATH="/opt/h0:${PATH}"
