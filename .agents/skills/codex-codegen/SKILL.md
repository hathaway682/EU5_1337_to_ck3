---
name: codex-codegen
description: >-
  Delegate substantial or long code/script implementation tasks to the local
  Codex CLI (`codex exec`) after Gemini completes the solution design and
  copywriting. Use only for long/complex coding tasks (e.g., multi-file or
  substantial feature/script work); handle short tasks and small edits
  directly in Gemini.
---

# Codex Codegen Workflow

Use this workflow only for long or substantial code/script tasks when delegating implementation to the local `codex` CLI while retaining design, copywriting, and verification in Gemini. For short tasks or small edits, implement directly in Gemini without invoking Codex.

## Division of Responsibilities

1. **Gemini owns**: requirements breakdown, technical design, file/scope boundaries, all narrative/localization copy (such as CK3 `desc` text), and final review/testing.
2. **Codex owns**: implementing the specified code or script edits within the assigned scope.

## Execution Steps

1. **Prepare the design brief** before invoking Codex:
   - State the exact goal, target files/directories, interfaces or behavior expected, and any exact copy/text strings Codex must insert verbatim.
   - Explicitly include applicable `AGENTS.md` constraints (e.g., execute strictly within scope, no unsolicited backups or defensive bloat).
2. **Invoke Codex non-interactively**:
   - Do **not** run bare `codex` (the global npm `0.122.0` wrapper fails on `~/.codex/config.toml`'s `service_tier = "default"` and `gpt-6.2-sol`). Use the Codex Desktop app's bundled `codex.exe`:
     `C:\Program Files\WindowsApps\OpenAI.Codex_26.1201.5006.0_x64__2p2nqsd0c76g0\app\resources\codex.exe`
     (If the WindowsApps version folder updates, look up `CODEX_CLI_PATH` in `C:\Users\DELL\.codex\config.toml` or `(Get-AppxPackage OpenAI.Codex).InstallLocation`.)
   - Pipe `$null` (or pipe the prompt via stdin with `-`) so PowerShell does not leave stdin open and hang on `Reading additional input from stdin...`, and pass `-c 'approval_policy="never"'` with `-s workspace-write` so file edits/commands are not rejected by `on-request`:
     ```powershell
     $null | & 'C:\Program Files\WindowsApps\OpenAI.Codex_26.1201.5006.0_x64__2p2nqsd0c76g0\app\resources\codex.exe' exec -C "<workspace_path>" -s workspace-write -c 'approval_policy="never"' -o "<scratch_last_msg.txt>" "<prompt>"
     ```
   - Add `--skip-git-repo-check` if the target directory is not a Git repository, and `-m <model>` only if overriding the default model in `config.toml`.
   - Note: `codex.exe exec` needs access to `C:\Users\DELL\.codex\` and outbound API network access, so run it with unsandboxed execution (`BypassSandbox: true`).
3. **Verify the result**:
   - Inspect changed files (`git diff` or `read_file`) and run only the relevant verification command/test for the requested change before reporting completion.
