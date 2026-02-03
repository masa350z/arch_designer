# Hooks

- protect_files.py:
  PreToolUse(Edit/Write) で、秘密情報や生成物などの編集を拒否する。

- ensure_arch_baseline.py:
  PreToolUse(Edit/Write) で、arch の基礎ファイルが揃っていない場合に編集を拒否する。

- arch_guard.py:
  PostToolUse(Edit/Write) と Stop で、correspondence / MODULE.md の基本整合をチェックし、
  重大なドリフトがあれば Claude に "続行して直せ" とブロックする（Stopは1回だけ）。
