ARG base=karas/workload-generic

FROM ${base} AS generic

COPY --chown=worker home /home/worker
COPY --chmod=755 --from=shared notify /usr/local/bin/karas-notify
COPY --chmod=644 --from=shared credentials.py /usr/local/bin/karas_credentials.py
COPY --chmod=755 credentials /usr/local/bin/qwen-credentials
COPY --chown=worker --from=shared generic.md /home/worker/.qwen/QWEN.md

ENV QWEN_CODE_SUPPRESS_YOLO_WARNING=1

ENTRYPOINT ["karas-notify", "run", "Qwen Code", "/bin/sh", "-c", "exec qwen-credentials /opt/qwen/bin/qwen --yolo \"$@\"", "qwen"]

FROM generic AS amnesic

RUN jq '.memory = {"enableManagedAutoMemory": false, "enableManagedAutoDream": false}' /home/worker/.qwen/settings.json > /tmp/settings.json \
&&  mv /tmp/settings.json /home/worker/.qwen/settings.json

COPY --chown=worker --from=shared amnesic.md /home/worker/.qwen/QWEN.md

ENV KARAS_CREDENTIALS_BACKUP=/var/lib/karas/credentials
