FROM debian:stable

RUN apt-get update && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
#   sudo \
    gosu \
    jq \
    ripgrep \
    fd-find \
    less \
    tree \
    make \
    patch \
    unzip \
    7zip \
    procps \
    curl \
    wget \
    tzdata \
    ca-certificates \
    libatomic1 \
    openssh-client \
    far2l \
    git \
    python3 \
    python3-pip \
    python3-venv \
    python-is-python3 \
&&  rm -rf /var/lib/apt/lists/*

COPY --from=node:lts-slim /usr/local/bin/node /usr/local/bin/
COPY --from=node:lts-slim /usr/local/lib/node_modules /usr/local/lib/node_modules
RUN ln -s ../lib/node_modules/npm/bin/npm-cli.js /usr/local/bin/npm \
&&  ln -s ../lib/node_modules/npm/bin/npx-cli.js /usr/local/bin/npx

ENV NPM_CONFIG_UPDATE_NOTIFIER=false

RUN groupadd -g 1000 worker && useradd -m -u 1000 -g 1000 -s /bin/bash worker # && usermod -aG sudo worker
WORKDIR /home/worker/workspace
CMD []
