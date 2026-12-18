def install(k):
    k.npm_install("@openai/codex")

def auth(k):
    return k.mount_credential("codex", "/var/lib/karas/credentials")
