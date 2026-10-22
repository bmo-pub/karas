def install(k):
    k.npm_install("@opencode/cli")

def auth(k):
    # Reap the detached service after credential restore stops it.
    k.run_args.append("--init")
    legacy = k.mount_credential("opencode", "/home/worker/.opencode/data/auth.json")
    backup = k.mount_credential("opencode2", "/home/worker/.opencode/data/credentials.json")
    return legacy and backup
