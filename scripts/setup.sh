#!/usr/bin/env bash
# Installs the toolkit from 03-toolkit.md on a fresh Linux x86-64 machine
# (e.g. a Claude Code cloud session). Safe to re-run: finished steps are skipped.
#
#   bash scripts/setup.sh            # everything
#   SKIP_LEAN=1 bash scripts/setup.sh  # skip Lean + Mathlib (the slow part)
set -euo pipefail

REPO="$(cd "$(dirname "$0")/.." && pwd)"
TOOLS="${ARISTOTELES_TOOLS:-$HOME/.local/aristoteles-tools}"
BIN="$HOME/.local/bin"
TLA_VERSION="v1.8.0"
PRISM_VERSION="4.8.1"
mkdir -p "$TOOLS" "$BIN"
export PATH="$BIN:$HOME/.elan/bin:$PATH"

log() { printf '\n==> %s\n' "$*"; }

# --- Python: simulation, SMT solvers, Storm -------------------------------
log "Python packages"
pip install -q --disable-pip-version-check \
  networkx numpy scipy matplotlib z3-solver cvc5 stormpy zstandard

# --- TLA+ (TLC model checker, needs Java) ---------------------------------
log "TLA+ $TLA_VERSION"
if [ ! -f "$TOOLS/tla2tools.jar" ]; then
  curl -sSfL -o "$TOOLS/tla2tools.jar" \
    "https://github.com/tlaplus/tlaplus/releases/download/$TLA_VERSION/tla2tools.jar"
fi
cat > "$BIN/tlc" <<EOF
#!/usr/bin/env bash
exec java -cp "$TOOLS/tla2tools.jar" tlc2.TLC "\$@"
EOF
chmod +x "$BIN/tlc"

# --- PRISM probabilistic model checker ------------------------------------
log "PRISM $PRISM_VERSION"
PRISM_DIR="$TOOLS/prism-$PRISM_VERSION-linux64-x86"
if [ ! -x "$PRISM_DIR/bin/prism" ]; then
  curl -sSfL "https://github.com/prismmodelchecker/prism/releases/download/v$PRISM_VERSION/prism-$PRISM_VERSION-linux64-x86.tar.gz" \
    | tar xz -C "$TOOLS"
  (cd "$PRISM_DIR" && ./install.sh >/dev/null)
fi
ln -sf "$PRISM_DIR/bin/prism" "$BIN/prism"

# --- Lean 4 + Mathlib -----------------------------------------------------
if [ "${SKIP_LEAN:-0}" != "1" ]; then
  log "Lean (elan)"
  if [ ! -x "$HOME/.elan/bin/elan" ]; then
    curl -sSfL https://raw.githubusercontent.com/leanprover/elan/master/elan-init.sh \
      | sh -s -- -y --default-toolchain none
  fi

  # The toolchain version is pinned in formal/lean-toolchain to match Mathlib.
  TC="$(tr -d '[:space:]' < "$REPO/formal/lean-toolchain")"   # leanprover/lean4:v4.35.0
  VER="${TC##*:}"                                              # v4.35.0
  TC_DIR="$HOME/.elan/toolchains/$(echo "$TC" | sed 's|/|--|; s|:|---|')"
  if [ ! -x "$TC_DIR/bin/lean" ]; then
    if ! elan toolchain install "$TC" 2>/dev/null; then
      # Fallback when releases.lean-lang.org is blocked: same archive, from GitHub.
      log "elan download failed; fetching Lean $VER from GitHub"
      ARCHIVE="$TOOLS/lean-$VER.tar.zst"
      curl -sSfL -o "$ARCHIVE" \
        "https://github.com/leanprover/lean4/releases/download/$VER/lean-${VER#v}-linux.tar.zst"
      mkdir -p "$TC_DIR"
      python3 - "$ARCHIVE" "$TC_DIR" <<'PY'
import sys, tarfile, zstandard
src, dst = sys.argv[1], sys.argv[2]
with open(src, "rb") as f:
    with tarfile.open(fileobj=zstandard.ZstdDecompressor().stream_reader(f), mode="r|") as t:
        for m in t:
            parts = m.name.split("/", 1)          # drop the top-level folder
            if len(parts) < 2 or not parts[1]:
                continue
            m.name = parts[1]
            t.extract(m, dst, filter="tar")
PY
      rm -f "$ARCHIVE"
    fi
  fi
  lean --version

  log "Mathlib (prebuilt cache from cache.mathlib.org)"
  cd "$REPO/formal"
  lake exe cache get
  lake build
fi

log "Done. Tools in $TOOLS, commands in $BIN"
echo "If needed: export PATH=\"$BIN:\$HOME/.elan/bin:\$PATH\""
