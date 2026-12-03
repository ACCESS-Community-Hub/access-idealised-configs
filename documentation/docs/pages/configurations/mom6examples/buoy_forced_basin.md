# buoy_forced_basin

!!! failure "Run status: :x: did not run"
    Tested on 2026-12-02 with `access-om3/2026.11.000`. The model goes numerically unstable: after about 105 model days (of the 100 years set by `DAYMAX = 36500`) it stops with `write_energy : Ocean velocity has been truncated too many times`.


!!! abstract "Description (as on the Overview)"
    - Set-up not recorded (this run failed)

    Read from this run's `MOM_parameter_doc.all`. Source: [upstream](https://github.com/NOAA-GFDL/MOM6-examples/tree/c1730b8efe16cf7f12fc8db588115cae50f3e802/ocean_only/buoy_forced_basin).

Configuration files: [`ocean_only/buoy_forced_basin`](https://github.com/NOAA-GFDL/MOM6-examples/tree/c1730b8efe16cf7f12fc8db588115cae50f3e802/ocean_only/buoy_forced_basin) in NOAA-GFDL/MOM6-examples, at commit [`c1730b8e`](https://github.com/NOAA-GFDL/MOM6-examples/commit/c1730b8efe16cf7f12fc8db588115cae50f3e802): the version this run used. (The model itself is the `mom6-solo` listed under [Provenance](#provenance).)

GFDL excludes this example from its own automated test suite (`EXCLUDE` in [`ocean_only/Makefile`](https://github.com/NOAA-GFDL/MOM6-examples/blob/c1730b8efe16cf7f12fc8db588115cae50f3e802/ocean_only/Makefile)).

!!! failure "Known issue"
    The model goes numerically unstable: after about 105 model days (of the 100 years set by `DAYMAX = 36500`) it stops with `write_energy : Ocean velocity has been truncated too many times`. GFDL also excludes this example from its own test suite.

## Run it yourself

From a Gadi **login node** (membership of NCI project `vk83` needed):

```bash
PROJECT=<your-project> bash buoy_forced_basin.sh
```

where `buoy_forced_basin.sh` is the script below (click to expand; copy button top-right). It is exactly the script that produced the results on this page.

??? example "buoy_forced_basin.sh"
    ```bash
    --8<-- "tested-configs/run_scripts/buoy_forced_basin.sh"
    ```

??? failure "End of the error log"
    ```text
    FATAL from PE     3: write_energy : Ocean velocity has been truncated too many times.
    FATAL from PE     4: write_energy : Ocean velocity has been truncated too many times.
    FATAL from PE     5: write_energy : Ocean velocity has been truncated too many times.
    FATAL from PE     2: write_energy : Ocean velocity has been truncated too many times.
    FATAL from PE     0: write_energy : Ocean velocity has been truncated too many times.
    ...
    mom6-solo          000000000060D9D6  write_energy             1026  MOM_sum_output.F90
    mom6-solo          000000000044E382  step_mom                 1180  MOM.F90
    mom6-solo          000000000043AA16  mom6                      493  MOM_driver.F90
    mom6-solo          000000000041339D  Unknown               Unknown  Unknown
    libc-2.28.so       000014C96D8B35C5  __libc_start_main     Unknown  Unknown
    mom6-solo          00000000004132BE  Unknown               Unknown  Unknown
    Image              PC                Routine            Line        Source             
    mom6-solo          00000000019BD3DF  Unknown               Unknown  Unknown
    mom6-solo          00000000006F8816  mom_error                 182  MOM_error_handler.F90
    mom6-solo          000000000060D9D6  write_energy             1026  MOM_sum_output.F90
    mom6-solo          000000000044E382  step_mom                 1180  MOM.F90
    mom6-solo          000000000043AA16  mom6                      493  MOM_driver.F90
    mom6-solo          000000000041339D  Unknown               Unknown  Unknown
    libc-2.28.so       0000146D2332A5C5  __libc_start_main     Unknown  Unknown
    mom6-solo          00000000004132BE  Unknown               Unknown  Unknown
    --------------------------------------------------------------------------
    MPI_ABORT was invoked on rank 1 in communicator MPI_COMM_WORLD
    with errorcode 1.

    NOTE: invoking MPI_ABORT causes Open MPI to kill all MPI processes.
    You may or may not see output from other processes, depending on
    exactly when Open MPI kills them.
    --------------------------------------------------------------------------
    [gadi-cpu-spr-0432.gadi.nci.org.au:2558578] 5 more processes have sent help message help-mpi-api.txt / mpi-abort
    [gadi-cpu-spr-0432.gadi.nci.org.au:2558578] Set MCA parameter "orte_base_help_aggregate" to 0 to see all help / error messages
    ```

## What we got

## Provenance

| What | Value |
|---|---|
| MOM6-examples | [`c1730b8efe16cf7f12fc8db588115cae50f3e802`](https://github.com/NOAA-GFDL/MOM6-examples/commit/c1730b8efe16cf7f12fc8db588115cae50f3e802) |
| ACCESS-OM3 module | `access-om3/2026.11.000` |
| MOM6 source code | `ACCESS-NRI/MOM6 2026.11.000 67ac459a870372751cf0b15bbd1b49614139d43a` |
| Executable | `/g/data/vk83/apps/spack/1.1/release/linux-x86_64_v4/access-mom6-2026.11.000-waepi33evn6gsl57uvfuqfysytvoy43c/bin/mom6-solo` |
| Executable md5 | `18eeec8ff65db2737c592497e705f0f1` |
| payu | `payu/1.3.6_1` (module `payu/1.3.6_1`) |
| Date tested | 2026-12-02 |
| PBS Job Id | `185718535.gadi-pbs` |
| PBS Exit Status | `1` |
| PBS Service Units | `0.22` |
| PBS NCPUs Requested | `6` |
| PBS Walltime Used | `00:01:05` |
| PBS Memory Used | `1.42GB` |

This example needs no input files: grid, bathymetry, initial state and forcing are all set analytically in `MOM_input`.

??? info "payu config.yaml written by the script"
    ```yaml
    # payu configuration for MOM6-examples/ocean_only/buoy_forced_basin (written by buoy_forced_basin.sh)
    project: tm70
    queue: normalsr          # mom6-solo is compiled for Sapphire Rapids nodes
    ncpus: 6
    walltime: 00:30:00
    jobname: buoy_forced_basin
    experiment: buoy_forced_basin
    laboratory: /g/data/tm70/cyb561/repos/claude/mom6-idealised-configs/runs/lab

    model: mom6
    exe: mom6-solo           # found on PATH once the module below is loaded


    modules:
      use:
        - /g/data/vk83/modules
      load:
        - access-om3/2026.11.000

    storage:                 # vk83: executable, ol01: input data
      gdata:
        - vk83
        - ol01

    collate: false           # mom6 writes un-split netCDF files when IO_LAYOUT = 1,1
    runlog: false            # don't commit run logs into the MOM6-examples clone
    metadata:
      enable: false
    ```

