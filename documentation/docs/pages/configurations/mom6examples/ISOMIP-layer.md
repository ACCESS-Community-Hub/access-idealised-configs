# ISOMIP / layer

!!! failure "Run status: :x: did not run"
    Tested on 2026-12-02 with `access-om3/2026.11.000`. Needs the ice-shelf file `INPUT/Ocean1_3D.nc`, which is not in the repository or in the GFDL input data (`initialize_topography_from_file: Unable to open INPUT/Ocean1_3D.nc`).


!!! abstract "Description (as on the Overview)"
    - Set-up not recorded (this run failed)

    Read from this run's `MOM_parameter_doc.all`. Source: [upstream](https://github.com/NOAA-GFDL/MOM6-examples/tree/c1730b8efe16cf7f12fc8db588115cae50f3e802/ocean_only/ISOMIP/layer).

Configuration files: [`ocean_only/ISOMIP/layer`](https://github.com/NOAA-GFDL/MOM6-examples/tree/c1730b8efe16cf7f12fc8db588115cae50f3e802/ocean_only/ISOMIP/layer) in NOAA-GFDL/MOM6-examples, at commit [`c1730b8e`](https://github.com/NOAA-GFDL/MOM6-examples/commit/c1730b8efe16cf7f12fc8db588115cae50f3e802): the version this run used. (The model itself is the `mom6-solo` listed under [Provenance](#provenance).)

GFDL excludes this example from its own automated test suite (`EXCLUDE` in [`ocean_only/Makefile`](https://github.com/NOAA-GFDL/MOM6-examples/blob/c1730b8efe16cf7f12fc8db588115cae50f3e802/ocean_only/Makefile)).

!!! failure "Known issue"
    Needs the ice-shelf file `INPUT/Ocean1_3D.nc`, which is not in the repository or in the GFDL input data (`initialize_topography_from_file: Unable to open INPUT/Ocean1_3D.nc`). GFDL also excludes the ISOMIP examples from its own test suite. For a working ice-shelf cavity case see [ISOMIP+ Ocean0](../isomip-plus.md).

!!! info "Workaround in the payu set-up (the MOM6-examples files are unchanged)"
    Nothing in the MOM6-examples files is changed: `MOM_input` and `MOM_override` are used as they are at the tested commit, so the model runs exactly as GFDL set it up. This example switches restart files off (`RESTART_CONTROL = -1`), and payu 1.3.6 cannot archive such a run: it deletes empty directories and then tries to move `work/<name>/RESTART`, which fails with `FileNotFoundError`. So the run script adds a payu `run` userscript to the `config.yaml` it writes (see `userscripts:` in the payu config.yaml under [Provenance](#provenance)). After the model finishes, the userscript creates `RESTART/` with a one-line `README`, and payu can then archive the run.

## Run it yourself

From a Gadi **login node** (membership of NCI project `vk83` needed):

```bash
PROJECT=<your-project> bash ISOMIP-layer.sh
```

where `ISOMIP-layer.sh` is the script below (click to expand; copy button top-right). It is exactly the script that produced the results on this page.

??? example "ISOMIP-layer.sh"
    ```bash
    --8<-- "tested-configs/run_scripts/ISOMIP-layer.sh"
    ```

??? failure "End of the error log"
    ```text
    FATAL from PE    23:  initialize_topography_from_file: Unable to open INPUT/Ocean1_3D.nc
    FATAL from PE     8:  initialize_topography_from_file: Unable to open INPUT/Ocean1_3D.nc
    FATAL from PE    10:  initialize_topography_from_file: Unable to open INPUT/Ocean1_3D.nc
    FATAL from PE    19:  initialize_topography_from_file: Unable to open INPUT/Ocean1_3D.nc
    FATAL from PE    20:  initialize_topography_from_file: Unable to open INPUT/Ocean1_3D.nc
    ...
    mom6-solo          0000000000472AE3  initialize_mom           3432  MOM.F90
    mom6-solo          0000000000439068  mom6                      284  MOM_driver.F90
    mom6-solo          000000000041339D  Unknown               Unknown  Unknown
    libc-2.28.so       000015083635D5C5  __libc_start_main     Unknown  Unknown
    mom6-solo          00000000004132BE  Unknown               Unknown  Unknown
    forrtl: error (78): process killed (SIGTERM)
    Image              PC                Routine            Line        Source             
    libpthread-2.28.s  0000147504446990  Unknown               Unknown  Unknown
    libpthread-2.28.s  0000147504445E20  nanosleep             Unknown  Unknown
    libopen-rte.so.40  000014750031544A  orte_show_help_no     Unknown  Unknown
    libopen-rte.so.40  00001475003157AC  orte_show_help        Unknown  Unknown
    libmpi.so.40.30.7  0000147504AAA00A  PMPI_Abort            Unknown  Unknown
    libmpi_mpifh.so    0000147504DF42AE  Unknown               Unknown  Unknown
    mom6-solo          00000000019BD3F5  Unknown               Unknown  Unknown
    mom6-solo          00000000006F8816  mom_error                 182  MOM_error_handler.F90
    mom6-solo          0000000000786525  initialize_ice_th         142  MOM_ice_shelf_initialize.F90
    mom6-solo          00000000007859C7  initialize_ice_th          87  MOM_ice_shelf_initialize.F90
    mom6-solo          0000000000775199  initialize_ice_sh        2116  MOM_ice_shelf.F90
    mom6-solo          0000000000472AE3  initialize_mom           3432  MOM.F90
    mom6-solo          0000000000439068  mom6                      284  MOM_driver.F90
    mom6-solo          000000000041339D  Unknown               Unknown  Unknown
    libc-2.28.so       0000147503E7D5C5  __libc_start_main     Unknown  Unknown
    mom6-solo          00000000004132BE  Unknown               Unknown  Unknown
    [gadi-cpu-spr-0432.gadi.nci.org.au:2598637] 23 more processes have sent help message help-mpi-api.txt / mpi-abort
    [gadi-cpu-spr-0432.gadi.nci.org.au:2598637] Set MCA parameter "orte_base_help_aggregate" to 0 to see all help / error messages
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
| PBS Job Id | `185718642.gadi-pbs` |
| PBS Exit Status | `1` |
| PBS Service Units | `0.20` |
| PBS NCPUs Requested | `24` |
| PBS Walltime Used | `00:00:15` |
| PBS Memory Used | `4.66GB` |

This example needs no input files: grid, bathymetry, initial state and forcing are all set analytically in `MOM_input`.

??? info "payu config.yaml written by the script"
    ```yaml
    # payu configuration for MOM6-examples/ocean_only/ISOMIP/layer (written by ISOMIP-layer.sh)
    project: tm70
    queue: normalsr          # mom6-solo is compiled for Sapphire Rapids nodes
    ncpus: 24
    walltime: 00:30:00
    jobname: ISOMIP-layer
    experiment: ISOMIP-layer
    laboratory: /g/data/tm70/cyb561/repos/claude/mom6-idealised-configs/runs/lab

    model: mom6
    exe: mom6-solo           # found on PATH once the module below is loaded

    userscripts:             # this example writes no restart files
      run: mkdir -p /g/data/tm70/cyb561/repos/claude/mom6-idealised-configs/runs/lab/work/ISOMIP-layer/RESTART && echo 'no restart files (RESTART_CONTROL = -1)' > /g/data/tm70/cyb561/repos/claude/mom6-idealised-configs/runs/lab/work/ISOMIP-layer/RESTART/README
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

