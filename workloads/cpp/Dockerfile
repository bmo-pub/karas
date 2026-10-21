ARG base=karas/base
FROM ${base}

RUN apt-get update && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
    g++ \
    clang \
    lld \
    libc++-dev \
    libc++abi-dev \
    libclang-rt-dev \
    scons \
    cmake \
    gdb \
    valgrind \
    linux-perf \
    clang-tidy \
    clang-format \
    cppcheck \
    libboost-all-dev \
&&  rm -rf /var/lib/apt/lists/*

USER worker
