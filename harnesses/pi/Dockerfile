ARG base=karas/workload-generic

FROM ${base} AS generic

COPY --chmod=755 --from=shared notify /usr/local/bin/karas-notify
COPY --chown=worker --from=shared generic.md /home/worker/.pi/agent/AGENTS.md

ENV PI_SKIP_VERSION_CHECK=1

ENTRYPOINT ["karas-notify", "run", "Pi", "/bin/sh", "-c", "exec /opt/pi/bin/pi \"$@\"", "pi"]

FROM generic AS amnesic

COPY --chown=worker --from=shared amnesic.md /home/worker/.pi/agent/AGENTS.md
