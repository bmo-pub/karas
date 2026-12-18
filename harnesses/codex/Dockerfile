ARG base=karas/workload-generic

FROM ${base} AS generic

COPY --chown=worker home /home/worker
COPY --chmod=755 --from=shared notify /usr/local/bin/karas-notify
COPY --chmod=644 --from=shared credentials.py /usr/local/bin/karas_credentials.py
COPY --chmod=755 --from=shared credentials /usr/local/bin/karas-credentials
COPY --chown=worker --from=shared generic.md /home/worker/.codex/AGENTS.md

ENTRYPOINT ["karas-notify", "run", "Codex", "/bin/sh", "-c", "exec karas-credentials /home/worker/.codex/auth.json /opt/codex/bin/codex --yolo \"$@\"", "codex"]

FROM generic AS amnesic

COPY --chown=worker --from=shared amnesic.md /home/worker/.codex/AGENTS.md

ENV KARAS_CREDENTIALS_BACKUP=/var/lib/karas/credentials

ENTRYPOINT ["karas-notify", "run", "Codex", "/bin/sh", "-c", "exec karas-credentials /home/worker/.codex/auth.json /opt/codex/bin/codex --yolo -c features.memories=false -c history.persistence=\"none\" \"$@\"", "codex"]
