# Project Context & Rules
- Environment: Android Termux (ARM64) with Python 3.14 and Termux:API installed.
- Goal: Build local hardware/system control scripts and API bridges using `subprocess` + `termux-*` CLI commands.
- Coding Rules:
  1. Always parse `termux-*` JSON outputs safely with `try-except`.
  2. Keep scripts lightweight and compatible with Termux without root.
  3. Test every Python script after creating or modifying it.
