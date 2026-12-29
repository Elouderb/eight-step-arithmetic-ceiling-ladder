#!/usr/bin/env python3
"""Run all deterministic Python verification suites bundled with this paper."""
import os
import subprocess
import sys
import time

SCRIPTS = ['verify_bruhat_tits_a2_building_padic_eisenstein_5d.py', 'verify_cyclotomic_allk_and_mphi_needles_5d.py', 'verify_eisenstein_bianchi_picard_ceilings_5d.py', 'verify_four_world_ceilings_finale_5d.py', 'verify_nonarchimedean_three_world_ceiling_5d.py', 'verify_padic_bruhat_tits_drinfeld_gyro_5d.py', 'verify_roots_of_unity_cyclotomic_multisection_5d.py']

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    env = os.environ.copy()
    for var in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
        env.setdefault(var, "4")
    total_t0 = time.time()
    for name in SCRIPTS:
        path = os.path.join(here, name)
        print(f"\n=== Running {name} ===")
        t0 = time.time()
        res = subprocess.run([sys.executable, "-u", path], env=env)
        dt = time.time() - t0
        if res.returncode != 0:
            print(f"FAILED: {name} (exit={res.returncode}, {dt:.2f}s)")
            sys.exit(res.returncode)
        print(f"PASSED: {name} ({dt:.2f}s)")
    print(f"\nALL {len(SCRIPTS)} VERIFICATION SUITES PASSED in {time.time() - total_t0:.2f}s.")

if __name__ == "__main__":
    main()
