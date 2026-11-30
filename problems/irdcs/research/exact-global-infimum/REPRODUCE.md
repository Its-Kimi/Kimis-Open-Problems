# Reproduce the exact-infimum proof

[Complete proof](EXACT_GLOBAL_INFIMUM.md) · [Current audit](../../AUDIT.md#exact-infimum-closure) · [Research revisions](../README.md)

The closure uses the byte-identical [V22 archive](../archives/irdcs_v22_exact_global_infimum.zip), including its nested V20, V19 and V18 inputs. It adds independent exact verification programs and preserves the completed replay logs in [logs/](logs/), together with [additional interface checks](fresh/).

## Environment and commands

The replay requires Python 3.13, Bash, a C++17 compiler with OpenMP, GMP development headers and the Python dependencies in [requirements.txt](requirements.txt). The recorded primary checks ran with Python 3.13.5, GCC 14.2.0 and GMP 6.3.0. Do not disable assertions.

From this directory:

~~~sh
sha256sum -c SHA256SUMS
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
bash replay.sh
~~~

The script verifies the original archive hash, extracts into an isolated temporary directory, runs the proof-critical checks in dependency order, stops on any error and prints the path to its new logs. It does not modify the archived inputs. Full exact replay can be computationally expensive. The checked-in logs are evidence of completed prior runs, not a promise of a fixed runtime. The independent small-length verifier uses the exact coefficient and certificate inputs included here.

## Scope

The computations verify the algebraic root, dual constraints, finite exclusions, geometry, density and spectral bounds used in the proof. The mathematical implications, rounding, weighted matching, exact completion and transcendence argument are in the consolidated proof itself. This is not a full Lean proof; the formal scope is recorded in the [Lean project](../../lean/README.md). Independent specialist review is still pending.
