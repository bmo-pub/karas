ARG base=karas/workload-generic

FROM ${base} AS generic

RUN mkdir -p \
    /home/worker/.opencode/data \
    /home/worker/.opencode/config \
    /home/worker/.opencode/cache \
    /home/worker/.opencode/state

COPY --chown=worker home /home/worker
COPY --chmod=755 --from=shared notify /usr/local/bin/karas-notify
COPY --chmod=644 --from=shared credentials.py /usr/local/bin/karas_credentials.py
COPY --chown=worker --from=shared generic.md /home/worker/.opencode/config/AGENTS.md
COPY --chmod=755 entrypoint.sh /usr/local/bin/opencode-entrypoint
COPY --chmod=755 credentials /usr/local/bin/opencode-credentials

ENTRYPOINT ["karas-notify", "run", "OpenCode", "/usr/local/bin/opencode-entrypoint"]

FROM generic AS amnesic

COPY --chown=worker --from=shared amnesic.md /home/worker/.opencode/config/AGENTS.md

ENV OPENCODE_PURE=1
