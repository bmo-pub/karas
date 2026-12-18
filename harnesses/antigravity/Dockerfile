ARG base=karas/workload-generic

FROM ${base} AS generic

COPY --chown=worker home /home/worker
COPY --chmod=755 --from=shared notify /usr/local/bin/karas-notify
COPY --chmod=644 --from=shared credentials.py /usr/local/bin/karas_credentials.py
COPY --chown=worker --from=shared generic.md /home/worker/.antigravity/GEMINI.md
COPY --chmod=755 entrypoint.sh /usr/local/bin/antigravity-entrypoint
COPY --chmod=755 credentials /usr/local/bin/antigravity-credentials

ENV AGY_CLI_FORCE_FILE_TOKEN_STORAGE=1 \
    AGY_CLI_DISABLE_AUTO_UPDATE=1

ENTRYPOINT ["karas-notify", "run", "Antigravity", "/usr/local/bin/antigravity-entrypoint"]

FROM generic AS amnesic

COPY --chown=worker --from=shared amnesic.md /home/worker/.antigravity/GEMINI.md

ENV KARAS_CREDENTIALS_BACKUP=/var/lib/karas/credentials
