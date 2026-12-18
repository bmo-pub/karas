INSTALLER_URL = "https://antigravity.google/cli/install.sh"


def install(k):
    k.run_in_base(
        "sh", "-c",
        f"curl -fsSL {INSTALLER_URL} -o /tmp/install.sh && bash /tmp/install.sh --dir /opt/antigravity/bin",
        args=["-e", "HOME=/tmp"],
    )


def auth(k):
    return k.mount_credential("antigravity", "/var/lib/karas/credentials")
