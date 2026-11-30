#!/usr/bin/env bash
# SPDX-License-Identifier: Apache-2.0
set -euo pipefail
BASE="$(cd "$(dirname "$0")" && pwd)"
WORK="$(mktemp -d "${TMPDIR:-/tmp}/irdcs-closure.XXXXXXXX")"
LOG="$WORK/logs"
mkdir -p "$LOG"
export OPENBLAS_NUM_THREADS="${IRDCS_BLAS_THREADS:-2}"
export OMP_NUM_THREADS="${IRDCS_OMP_THREADS:-2}"
unset PYTHONOPTIMIZE
PYTHON="${PYTHON:-python3}"
"$PYTHON" - "$BASE" "$WORK" <<'PY'
import sys, pathlib, zipfile, shutil, hashlib
base, work = map(pathlib.Path,sys.argv[1:]); z=base.parent/'archives'/'irdcs_v22_exact_global_infimum.zip'
assert hashlib.sha256(z.read_bytes()).hexdigest()=='0c7ab45a97d579bb86a83e12e501b1d6312f65619fb18fda07e872c01c7000ef'
v22=work/'v22'; zipfile.ZipFile(z).extractall(v22)
v20=v22/'prior_v20'; zipfile.ZipFile(v22/'prior_v20.zip').extractall(v20)
zipfile.ZipFile(v20/'prior_v19.zip').extractall(v20/'prior_v19')
v19=v20/'prior_v19'/'irdcs_v19'; v18=v19/'prior_v18';zipfile.ZipFile(v19/'prior_v18.zip').extractall(v18)
shutil.copy2(base/'independent'/'certify_spectral_hardened.py',v18/'certify_spectral_hardened.py')
PY
V22="$WORK/v22"
V20="$V22/prior_v20"
V19="$V20/prior_v19/irdcs_v19"
V18="$V19/prior_v18"
run() { local dir="$1" name="$2"; shift 2; printf '\n=== %s ===\n' "$name"; (cd "$dir" && "$@") 2>&1 | tee "$LOG/$name.log"; }
run "$V20" root "$PYTHON" certify_root_tight.py
run "$V20" dual "$PYTHON" exact_dual_value.py
run "$V19" high_rank "$PYTHON" high_rank_gap4000.py
run "$V19" band "$PYTHON" band_gap1000.py
run "$V19" hinge "$PYTHON" hinge1000.py
run "$V20" lattice_identity "$PYTHON" -c 'import lattice_scan'
run "$V20" lattice "$PYTHON" verify_lattice.py certificate_small.json certificate_large.json
run "$V20" profiles "$PYTHON" verify_profiles.py cross_profiles.txt
run "$V20" coverage_of_blocks "$PYTHON" -c 'import json,pathlib; p=pathlib.Path("."); blocks=[b for f in ("certificate_small.json","certificate_large.json") for b in json.loads((p/f).read_text())]; assert blocks[0]["start"]==4001 and blocks[-1]["end"]==10**27; assert all(a["end"]+1==b["start"] for a,b in zip(blocks,blocks[1:])); assert sorted(r for b in blocks for r in b["profiles"])==sorted([r[:1]+r[3:] for r in [list(map(int,l.split())) for l in (p/"cross_profiles.txt").read_text().splitlines()]]); print("PASS exact block endpoints, contiguity and profile input agreement")'
run "$V19/finite" finite_analytic "$PYTHON" finite_analytic.py 0.986269192481303
run "$V19/finite" cardinality "$PYTHON" cardinality.py 0.986269192481303
run "$V19/finite" profilecheck "$PYTHON" profilecheck.py 0.986269192481303
mkdir "$WORK/independent"
cp "$BASE/independent/"{verify_small_independent.cpp,coeffs.txt,certs.txt} "$WORK/independent/"
run "$WORK/independent" build_small g++ -O3 -std=c++17 -fopenmp verify_small_independent.cpp -lgmpxx -lgmp -o verify_small_independent
run "$WORK/independent" independent_small ./verify_small_independent
run "$V22" zones "$PYTHON" verify_zones.py
run "$V22" polygons "$PYTHON" verify_polygons.py
run "$V18" kernel "$PYTHON" verify_kernel.py
run "$V18" transfer "$PYTHON" verify_transfer.py
run "$V18" spectral "$PYTHON" certify_spectral_hardened.py
run "$BASE" transport "$PYTHON" independent/verify_transport.py "$V22/root.json"
run "$BASE" closure_interfaces "$PYTHON" independent/check_closure_interfaces.py "$V22"
run "$V18" build_density g++ -O3 -std=c++17 verify_density.cpp -lgmpxx -lgmp -o verify_density
run "$V18" density ./verify_density density_exact.txt
printf '\nPASS all replay commands; fresh logs: %s\n' "$LOG"
