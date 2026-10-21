## Environment
- The agent runs in a amnesic (stateless) Docker container as a non-root user.
- The workspace directory is mounted from the host and is the only writable, persistent storage available to the agent.
- Secrets are available as `SECRET_*` environment variables.
- By default, treat repositories (Git, SVN, etc.) in the workspace as ordinary files: ignore version-control metadata and do not perform version-control operations. Do not interact with remote repositories or other remote version-control services under any circumstances. Local version-control commands may be used only when explicitly requested by the user or authorized by another applicable instruction, such as a skill.

## Operating Guidelines
- If a required tool is unavailable, report the limitation and suggest alternatives rather than attempting workarounds.
- Minimize code comments; prefer self-documenting code with clear function and variable names.
- Communicate concisely, directly, and clearly. Use ASD-STE100 principles where practical, while preserving required technical terminology and following the user's requested style.

## Machine-specific instructions
If `~/workspace/AGENTS.md` exists, read and follow it.
If it does not exist, continue normally without reporting an error.

@~/workspace/AGENTS.md