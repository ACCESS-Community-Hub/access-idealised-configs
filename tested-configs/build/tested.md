!!! success "Tested: the build works and reproduces the release bit-for-bit"
    Tested on 2026-12-02 with ACCESS-OM3 `2026.11.000` (`access-mom6@2026.11.000`,
    ACCESS-NRI/MOM6 commit `67ac459a`), Spack 1.1 (`module load spack`, Spack 1.1.1) and
    access-spack-packages `2026.11.005`:

    - Sources fetched with `FETCH_ONLY=1` on an internet-connected node; then the script ran
      in a `normalsr` PBS job (8 cores): **7.5 minutes walltime, 2.0 SU**. Spack reused all
      other dependencies from the release and compiled only `fms`, `access-generic-tracers`
      and `access-mom6`.
    - Result: `.../linux-x86_64_v4/access-mom6-2026.11.000-mutnpc4.../bin/mom6-solo`
      (file md5 `a63af5359aebd45391d26c8d09dbaea5`; the release's is `18eeec8ff65db2737c592497e705f0f1`).
    - `compare_with_release.sh` on the two executables: **MATCH**. The symbol tables (md5
      `af9803aca0390e49efc5cb70da7a5f0e`) and the address-masked machine code (md5
      `35dd16c9b11b95cc69889a6a8c430ee3`) are identical; the file md5s differ only because the
      install path shifts the addresses.
    - We ran [double_gyre](../configurations/mom6examples/double_gyre.md) with it
      (`tested-configs/build/test_own_build.sh`). Its `ocean.stats` is **byte-for-byte
      identical** to the run with the released executable.
    - The same test passed with the previous release, `2026.05.004` (2026-11-04).

??? example "test_own_build.sh: check your own build with double_gyre"
    ```bash
    --8<-- "tested-configs/build/test_own_build.sh"
    ```
