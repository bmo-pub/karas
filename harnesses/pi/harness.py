def install(k):
    k.npm_install("@earendil-works/pi-coding-agent", args=["-e", "npm_config_ignore_scripts=true"])


def auth(k):
    return k.mount_credential("pi", "/home/worker/.pi/agent/auth.json")
