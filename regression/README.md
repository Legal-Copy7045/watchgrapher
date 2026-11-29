# Regression

Follows the project standard (STANDARD.md section 3); the global `/regression` and `/full-check` skills drive it.

    python3 regression/run.py check              ci + unit (under a minute): before a pull request is ready
    python3 regression/run.py                    every stage: ci, unit, device (host C++ build, DSP vs Python,
                                                 streaming, USB audio parser, firmware build), live, manual
    python3 regression/run.py full-check-due     whether a release needs a full check first
    python3 regression/run.py manual "<key>" pass --note "..."   record a check on the real board

Needs `pip install numpy scipy pyyaml`, plus `cmake` and a C++ compiler for the device stage, and PlatformIO
(`pip install platformio==6.2.0`) for the firmware build, which is skipped without it.

- `profile.yaml` stages and material paths; `catalogue/` features -> checks; `claims.yaml` security claims;
  `manual.yaml` the checks only a person with the board can do; `ids/` stable check IDs (append-only).
- Results go to `regression/out/` (not committed).
