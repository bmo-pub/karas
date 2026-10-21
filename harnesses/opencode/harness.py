def install(k):
    k.npm_install("@opencode/cli")

def auth(k):
    return k.mount_credential("opencode", "/home/worker/.opencode/data/auth.json")
