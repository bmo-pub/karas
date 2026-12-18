def install(k):
    k.npm_install("@qwen-code/qwen-code")


def auth(k):
    return k.mount_credential("qwen", "/var/lib/karas/credentials")
