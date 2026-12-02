# tides_025

!!! failure "Run status: :x: did not run"
    Tested on 2026-12-02 with `access-om3/2026.11.000`. Needs the OM4 1/4° grid files (`ocean_hgrid.nc`, `ocean_topog.nc`, `All_edits.nc`) in `INPUT/`, which the repository does not link (`set_grid_metrics_from_mosaic: Unable to open INPUT/ocean_hgrid.nc`).


!!! abstract "Description (as on the Overview)"
    - Set-up not recorded (this run failed)

    Read from this run's `MOM_parameter_doc.all`. Source: [upstream](https://github.com/NOAA-GFDL/MOM6-examples/tree/c1730b8efe16cf7f12fc8db588115cae50f3e802/ocean_only/tides_025).

Configuration files: [`ocean_only/tides_025`](https://github.com/NOAA-GFDL/MOM6-examples/tree/c1730b8efe16cf7f12fc8db588115cae50f3e802/ocean_only/tides_025) in NOAA-GFDL/MOM6-examples, at commit [`c1730b8e`](https://github.com/NOAA-GFDL/MOM6-examples/commit/c1730b8efe16cf7f12fc8db588115cae50f3e802): the version this run used. (The model itself is the `mom6-solo` listed under [Provenance](#provenance).)

GFDL excludes this example from its own automated test suite (`EXCLUDE` in [`ocean_only/Makefile`](https://github.com/NOAA-GFDL/MOM6-examples/blob/c1730b8efe16cf7f12fc8db588115cae50f3e802/ocean_only/Makefile)).

!!! failure "Known issue"
    Needs the OM4 1/4° grid files (`ocean_hgrid.nc`, `ocean_topog.nc`, `All_edits.nc`) in `INPUT/`, which the repository does not link (`set_grid_metrics_from_mosaic: Unable to open INPUT/ocean_hgrid.nc`). GFDL also excludes this example from its own test suite.

## Run it yourself

From a Gadi **login node** (membership of NCI project `vk83` needed):

```bash
PROJECT=<your-project> bash tides_025.sh
```

where `tides_025.sh` is the script below (click to expand; copy button top-right). It is exactly the script that produced the results on this page.

??? example "tides_025.sh"
    ```bash
    --8<-- "tested-configs/run_scripts/tides_025.sh"
    ```

??? failure "End of the error log"
    ```text
    FATAL from PE    11:  set_grid_metrics_from_mosaic: Unable to open INPUT/ocean_hgrid.nc
    FATAL from PE    18:  set_grid_metrics_from_mosaic: Unable to open INPUT/ocean_hgrid.nc
    FATAL from PE     1:  set_grid_metrics_from_mosaic: Unable to open INPUT/ocean_hgrid.nc
    FATAL from PE     2:  set_grid_metrics_from_mosaic: Unable to open INPUT/ocean_hgrid.nc
    FATAL from PE    33:  set_grid_metrics_from_mosaic: Unable to open INPUT/ocean_hgrid.nc
    ...
    mom6-solo          00000000004132BE  Unknown               Unknown  Unknown
    Image              PC                Routine            Line        Source             
    mom6-solo          00000000019BD3DF  Unknown               Unknown  Unknown
    mom6-solo          00000000006F8816  mom_error                 182  MOM_error_handler.F90
    mom6-solo          00000000007982BE  set_grid_metrics_         204  MOM_grid_initialize.F90
    mom6-solo          0000000000796D2D  set_grid_metrics           92  MOM_grid_initialize.F90
    mom6-solo          000000000079481A  mom_initialize_fi          78  MOM_fixed_initialization.F90
    mom6-solo          000000000046ACED  initialize_mom           3018  MOM.F90
    mom6-solo          0000000000439068  mom6                      284  MOM_driver.F90
    mom6-solo          000000000041339D  Unknown               Unknown  Unknown
    libc-2.28.so       0000149D25FE75C5  __libc_start_main     Unknown  Unknown
    mom6-solo          00000000004132BE  Unknown               Unknown  Unknown
    Image              PC                Routine            Line        Source             
    mom6-solo          00000000019BD3DF  Unknown               Unknown  Unknown
    mom6-solo          00000000006F8816  mom_error                 182  MOM_error_handler.F90
    mom6-solo          00000000007982BE  set_grid_metrics_         204  MOM_grid_initialize.F90
    mom6-solo          0000000000796D2D  set_grid_metrics           92  MOM_grid_initialize.F90
    mom6-solo          000000000079481A  mom_initialize_fi          78  MOM_fixed_initialization.F90
    mom6-solo          000000000046ACED  initialize_mom           3018  MOM.F90
    mom6-solo          0000000000439068  mom6                      284  MOM_driver.F90
    mom6-solo          000000000041339D  Unknown               Unknown  Unknown
    libc-2.28.so       00001468D73DD5C5  __libc_start_main     Unknown  Unknown
    mom6-solo          00000000004132BE  Unknown               Unknown  Unknown
    [gadi-cpu-spr-0192.gadi.nci.org.au:805977] 478 more processes have sent help message help-mpi-api.txt / mpi-abort
    [gadi-cpu-spr-0192.gadi.nci.org.au:805977] Set MCA parameter "orte_base_help_aggregate" to 0 to see all help / error messages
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
| PBS Job Id | `185718783.gadi-pbs` |
| PBS Exit Status | `1` |
| PBS Service Units | `14.73` |
| PBS NCPUs Requested | `520` |
| PBS Walltime Used | `00:00:51` |
| PBS Memory Used | `99.96GB` |

??? info "Input files and md5 hashes (from payu `manifests/input.yaml`)"
    | File | md5 | Comes from |
    |---|---|---|
    | `INPUT/MOM_channels_global_025` | `1370f6237715504e67d36784f0d6f47b` | MOM6-examples: `ocean_only/tides_025/INPUT/MOM_channels_global_025` |
    | `INPUT/interface_IC_2layer.cdl` | `c851a96db606df249b191e56aaca33a8` | MOM6-examples: `ocean_only/tides_025/INPUT/interface_IC_2layer.cdl` |

??? info "payu config.yaml written by the script"
    ```yaml
    # payu configuration for MOM6-examples/ocean_only/tides_025 (written by tides_025.sh)
    project: tm70
    queue: normalsr          # mom6-solo is compiled for Sapphire Rapids nodes
    ncpus: 480
    walltime: 01:00:00
    jobname: tides_025
    experiment: tides_025
    laboratory: /g/data/tm70/cyb561/repos/claude/mom6-idealised-configs/runs/lab

    model: mom6
    exe: mom6-solo           # found on PATH once the module below is loaded
    input: /g/data/tm70/cyb561/repos/claude/mom6-idealised-configs/runs/MOM6-examples/ocean_only/tides_025/INPUT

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

