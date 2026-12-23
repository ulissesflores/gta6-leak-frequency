# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
#
# Record the README demo GIF (light theme): seal check, then the full replication.
#
# This VHS tape types two commands in a clean shell from the repository root, with no network:
# the check of the SHA-256 seal of the package, then run_all.py, which recomputes the sealed
# hash chain from shipped files and manifest hashes, rebuilds the union of the three searches, recomputes the
# derived counts, checks the number inventory against its source fields and runs the tests.
#
# Inputs
# ------
# - the repository at its final seal, with an environment where the pinned requirements are
#   installed (make_provenance.py and run_all.py are executed by the tape)
#
# Outputs
# -------
# - assets/demo/verify-light.gif
#
# Usage
# -----
# vhs assets/demo/verify-light.tape
#
# Status
# ------
# Recorded after the final seal; not part of the sealed evidence.
#
# Author
# ------
# Carlos Ulisses Flores (Codex Hash Research Laboratory),
# ORCID https://orcid.org/0000-0002-6034-7765.
# Repository: https://github.com/ulissesflores/gta6-leak-frequency

Output assets/demo/verify-light.gif
Set Shell "bash"
Set FontSize 14
Set Width 1280
Set Height 420
Set Padding 24
Set Theme "Builtin Light"
Set TypingSpeed 30ms
Env PS1 "$ "
Env PYTHONDONTWRITEBYTECODE "1"
Hide
Type "clear" Enter
Show
Type "# 1. The seal: SHA-256 of every sealed file and one chain hash (standard library only)" Enter
Sleep 400ms
Type "python3 -I make_provenance.py --verify" Enter
Sleep 3s
Type "# 2. Recompute the shipped leaves of the chain and the derived counts, check the inventory, run the tests" Enter
Sleep 400ms
Type "python run_all.py" Enter
Wait+Screen@120s /ALL STEPS PASSED/
Sleep 6s
