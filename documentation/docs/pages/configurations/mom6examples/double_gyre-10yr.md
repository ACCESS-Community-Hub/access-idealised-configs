# double_gyre / 10yr

!!! success "Run status: :white_check_mark: ran successfully"
    Tested on 2026-12-02 with `access-om3/2026.11.000` (`mom6-solo`): 8 cores, walltime used 00:03:07, 0.83 SU. Details further down this page.


!!! abstract "Description (as on the Overview)"
    Variant of [`double_gyre`](double_gyre.md) with `DAYMAX=3650.0`.

    - **Grid:** 44 x 40 points, 2 layers/levels (`GRID_CONFIG = spherical`)
    - **Vertical coordinate:** layer mode (no regridding)
    - **Topography:** `TOPO_CONFIG = spoon`
    - **Surface forcing:** `WIND_CONFIG = 2gyre`, `BUOY_CONFIG = zero`
    - **Run length:** 3650 days

    Read from this run's `MOM_parameter_doc.all`. Source: [upstream](https://github.com/NOAA-GFDL/MOM6-examples/tree/c1730b8efe16cf7f12fc8db588115cae50f3e802/ocean_only/double_gyre).

This is a copy of [double_gyre](double_gyre.md) with these lines added to `MOM_override`, e.g. to run long enough to see a spun-up state:

```text
#override DAYMAX = 3650.0
```

Configuration files: [`ocean_only/double_gyre`](https://github.com/NOAA-GFDL/MOM6-examples/tree/c1730b8efe16cf7f12fc8db588115cae50f3e802/ocean_only/double_gyre) in NOAA-GFDL/MOM6-examples, at commit [`c1730b8e`](https://github.com/NOAA-GFDL/MOM6-examples/commit/c1730b8efe16cf7f12fc8db588115cae50f3e802): the version this run used. (The model itself is the `mom6-solo` listed under [Provenance](#provenance).)

## Run it yourself

From a Gadi **login node** (membership of NCI project `vk83` needed):

```bash
PROJECT=<your-project> bash double_gyre-10yr.sh
```

where `double_gyre-10yr.sh` is the script below (click to expand; copy button top-right). It is exactly the script that produced the results on this page.

??? example "double_gyre-10yr.sh"
    ```bash
    --8<-- "tested-configs/run_scripts/double_gyre-10yr.sh"
    ```

## What we got

Last lines of `ocean.stats`:

```text
262584,    3647.000,     0, En 1.4994784574602250E-02, CFL  0.00269, SL  3.3111E-12, Mass 5.28818E+18, Me -1.82E-18
262656,    3648.000,     0, En 1.4994782453774285E-02, CFL  0.00269, SL  3.3111E-12, Mass 5.28818E+18, Me  9.18E-18
262728,    3649.000,     0, En 1.4994780316799525E-02, CFL  0.00269, SL  3.3111E-12, Mass 5.28818E+18, Me -3.66E-18
262800,    3650.000,     0, En 1.4994778134068116E-02, CFL  0.00269, SL  3.3111E-12, Mass 5.28818E+18, Me -1.19E-17
```

Compared with the previous tested release, `access-om3/2026.05.004` (tested 2026-11-04): `ocean.stats` is **identical**, bit for bit, so the answers did not change.

## Domain, forcing and output

Made by running the notebook [`explore_run.ipynb`](https://github.com/ACCESS-Community-Hub/access-idealised-configs/blob/main/tested-configs/notebooks/explore_run.ipynb) on this run's output folder; it only plots files MOM6 wrote during the run. **[See the notebook with its code](../notebooks/double_gyre-10yr.md)**.

### Set-up


Values from this run's `MOM_parameter_doc.all`:

| Parameter | Value |
|---|---|
| `NIGLOBAL` | `44` |
| `NJGLOBAL` | `40` |
| `NK` | `2` |
| `GRID_CONFIG` | `spherical` |
| `TOPO_CONFIG` | `spoon` |
| `REENTRANT_X` | `False` |
| `REENTRANT_Y` | `False` |
| `USE_REGRIDDING` | `False` |
| `ENABLE_THERMODYNAMICS` | `False` |
| `THICKNESS_CONFIG` | `uniform` |
| `WIND_CONFIG` | `2gyre` |
| `BUOY_CONFIG` | `zero` |
| `ICE_SHELF` | `False` |
| `DT` | `1200.0` |
| `DT_THERM` | `2400.0` |
| `DAYMAX` | `3650.0` |


### Domain and bottom depth


Grid: 44 x 40 points (`GRID_CONFIG = spherical`), x from 0.25 to 21.75 degrees_east, y from 30.25 to 49.75 degrees_north. Bottom depth `D` from 105.179 to 2000 m (`TOPO_CONFIG = spoon`).



    
![png](../../../assets/tested-configs/notebooks/double_gyre-10yr/notebook_8_1.png)
    


### Initial state


MOM6 did not write an initial-state file for this run (it does when `SAVE_INITIAL_CONDS = True`), so the initial state is not shown here; see the run's `MOM_parameter_doc.all` (`THICKNESS_CONFIG = uniform`, `TS_CONFIG = n/a`).


### Surface forcing


No surface forcing is saved in this run's diagnostics. The forcing is set by `WIND_CONFIG = 2gyre` and `BUOY_CONFIG = zero` (see the MOM6 documentation for these options).


### Energy and stability through the run


    
![png](../../../assets/tested-configs/notebooks/double_gyre-10yr/notebook_14_0.png)
    



From `ocean.stats.nc`: 3651 records; time axis in days.


### Final state


`e` at the last record of `prog__0010_004.nc` (snapshot).



    
![png](../../../assets/tested-configs/notebooks/double_gyre-10yr/notebook_16_1.png)

## Parameters compared with the reference

<span class="chip a">A</span> GFDL's file in MOM6-examples (`c1730b8e`): [`MOM_parameter_doc.all`](https://github.com/NOAA-GFDL/MOM6-examples/blob/c1730b8efe16cf7f12fc8db588115cae50f3e802/ocean_only/double_gyre/MOM_parameter_doc.all)  
<span class="chip b">B</span> this run: [`MOM_parameter_doc.all`](../parameters/double_gyre-10yr.md) in the run's output, `/scratch/<your-project>/$USER/mom6-examples/archive/double_gyre-10yr/output000/MOM_parameter_doc.all` when you run the script

**1** parameter values differ; **5** parameters exist only in this run's MOM6 version and **0** only in the reference (new, removed or renamed parameters). Values are compared ignoring quotes, case and number formatting. Parameter names link to a search of the MOM6 source; reference values link to their line on GitHub and this run's line numbers to its file.

<table class="diff" markdown="1"><thead><tr><th>Parameter</th><th>Units</th><th>A: reference</th><th>B: this run</th></tr></thead><tbody markdown="1"><tr class="mod"><td colspan="4">MOM_main (MOM_driver)</td></tr><tr class="param" markdown="1"><td><a href="https://github.com/mom-ocean/MOM6/search?q=DAYMAX" target="_blank" rel="noopener">DAYMAX</a></td><td class="units">days</td><td class="val a" data-label="A: reference"><a href="https://github.com/NOAA-GFDL/MOM6-examples/blob/c1730b8efe16cf7f12fc8db588115cae50f3e802/ocean_only/double_gyre/MOM_parameter_doc.all#L1325" target="_blank" rel="noopener">10.0</a></td><td class="val b" data-label="B: this run" markdown="span">3650.0 [line 1344](../parameters/double_gyre-10yr.md#L1344){.ln}</td></tr></tbody></table>

??? note "Parameters in only one of the two files (5)"
    <table class="diff" markdown="1"><thead><tr><th>Parameter</th><th>Units</th><th>A: reference</th><th>B: this run</th></tr></thead><tbody markdown="1"><tr class="mod"><td colspan="4">MOM_hor_visc</td></tr><tr class="param" markdown="1"><td><a href="https://github.com/mom-ocean/MOM6/search?q=OBC_SPECIFIED_STRAIN_BUG" target="_blank" rel="noopener">OBC_SPECIFIED_STRAIN_BUG</a></td><td class="units">Boolean</td><td class="val a unset" data-label="A: reference">(not in this version)</td><td class="val b" data-label="B: this run" markdown="span">True [line 962](../parameters/double_gyre-10yr.md#L962){.ln}</td></tr><tr class="mod"><td colspan="4">MOM_PressureForce_FV</td></tr><tr class="param" markdown="1"><td><a href="https://github.com/mom-ocean/MOM6/search?q=RHO_PGF_REF_BUG" target="_blank" rel="noopener">RHO_PGF_REF_BUG</a></td><td class="units">Boolean</td><td class="val a unset" data-label="A: reference">(not in this version)</td><td class="val b" data-label="B: this run" markdown="span">True [line 860](../parameters/double_gyre-10yr.md#L860){.ln}</td></tr><tr class="mod"><td colspan="4">MOM_restart</td></tr><tr class="param" markdown="1"><td><a href="https://github.com/mom-ocean/MOM6/search?q=RESTART_STAGGERED_CHECKSUMS_BUG" target="_blank" rel="noopener">RESTART_STAGGERED_CHECKSUMS_BUG</a></td><td class="units">Boolean</td><td class="val a unset" data-label="A: reference">(not in this version)</td><td class="val b" data-label="B: this run" markdown="span">True [line 320](../parameters/double_gyre-10yr.md#L320){.ln}</td></tr><tr class="mod"><td colspan="4">MOM_tracer_flow_control</td></tr><tr class="param" markdown="1"><td><a href="https://github.com/mom-ocean/MOM6/search?q=USE_FILE_DYES" target="_blank" rel="noopener">USE_FILE_DYES</a></td><td class="units">Boolean</td><td class="val a unset" data-label="A: reference">(not in this version)</td><td class="val b" data-label="B: this run" markdown="span">False [line 349](../parameters/double_gyre-10yr.md#L349){.ln}</td></tr><tr class="mod"><td colspan="4">MOM_vert_friction</td></tr><tr class="param" markdown="1"><td><a href="https://github.com/mom-ocean/MOM6/search?q=CFL_REPORT_FOLLOW" target="_blank" rel="noopener">CFL_REPORT_FOLLOW</a></td><td class="units">Boolean</td><td class="val a unset" data-label="A: reference">(not in this version)</td><td class="val b" data-label="B: this run" markdown="span">False [line 1014](../parameters/double_gyre-10yr.md#L1014){.ln}</td></tr></tbody></table>

## Provenance

| What | Value |
|---|---|
| MOM6-examples | [`c1730b8efe16cf7f12fc8db588115cae50f3e802`](https://github.com/NOAA-GFDL/MOM6-examples/commit/c1730b8efe16cf7f12fc8db588115cae50f3e802) |
| ACCESS-OM3 module | `access-om3/2026.11.000` |
| MOM6 source code | `ACCESS-NRI/MOM6 2026.11.000 67ac459a870372751cf0b15bbd1b49614139d43a` |
| Executable | `/g/data/vk83/apps/spack/1.1/release/linux-x86_64_v4/access-mom6-2026.11.000-waepi33evn6gsl57uvfuqfysytvoy43c/bin/mom6-solo` |
| Executable md5 | `18eeec8ff65db2737c592497e705f0f1` |
| payu | `1.3.6_1` (module `payu/1.3.6_1`) |
| Date tested | 2026-12-02 |
| PBS Job Id | `185718499.gadi-pbs` |
| PBS Exit Status | `0` |
| PBS Service Units | `0.83` |
| PBS NCPUs Requested | `8` |
| PBS Walltime Used | `00:03:07` |
| PBS Memory Used | `1.97GB` |

This example needs no input files: grid, bathymetry, initial state and forcing are all set analytically in `MOM_input`.

??? info "Run-time environment (selected variables from payu's `env.yaml`)"
    | Variable | Value |
    |---|---|
    | `LD_LIBRARY_PATH` | `/apps/openmpi/4.1.7/lib:/apps/openmpi/4.1.7/lib/profilers` |
    | `LOADEDMODULES` | `openmpi/4.1.7:access3-share/2026.03.004-4lwyvn5:access-cice/CICE6.6.3-2026.11.0-vyg4k3r:access-mocsy/2025.07.002-a4hpk6v:access-generic-tracers/2026.10.000-isy5g3g:access-mom6/2026.11.000-waepi33:access-ww3/2026.03.002-hmsubz2:access3/2026.03.004-jv62ykk:access-om3/2026.11.000:pbs` |
    | `OMPI_MCA_orte_tmpdir_base` | `/jobfs/185718499.gadi-pbs` |
    | `PAYU_TELEMETRY_ENV_VERSION` | `1.3.6_1` |
    | `PBS_NCI_NCPUS_PER_NODE` | `104` |
    | `PBS_NCPUS` | `8` |
    | `PBS_QUEUE` | `normalsr-exec` |

??? info "payu config.yaml written by the script"
    ```yaml
    # payu configuration for MOM6-examples/ocean_only/double_gyre_10yr (written by double_gyre-10yr.sh)
    project: tm70
    queue: normalsr          # mom6-solo is compiled for Sapphire Rapids nodes
    ncpus: 8
    walltime: 02:00:00
    jobname: double_gyre-10yr
    experiment: double_gyre-10yr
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

??? info "Output files"
    | File | Size | What it is |
    |---|---|---|
    | `Depth_list.nc` | 0.02 MB | Ocean area and volume as a function of depth, used for the energy diagnostics |
    | `Vertical_coordinate.nc` | 0.00 MB | The vertical coordinate: target values of the layers or levels |
    | `ave_prog__0001_003.nc` | 5.73 MB | Diagnostics set in `diag_table`: time averages of `u`, `v`, `h`, `e`, every 5 days |
    | `ave_prog__0002_003.nc` | 5.73 MB | Diagnostics set in `diag_table`: time averages of `u`, `v`, `h`, `e`, every 5 days |
    | `ave_prog__0003_003.nc` | 5.73 MB | Diagnostics set in `diag_table`: time averages of `u`, `v`, `h`, `e`, every 5 days |
    | `ave_prog__0004_003.nc` | 5.73 MB | Diagnostics set in `diag_table`: time averages of `u`, `v`, `h`, `e`, every 5 days |
    | `ave_prog__0005_002.nc` | 5.73 MB | Diagnostics set in `diag_table`: time averages of `u`, `v`, `h`, `e`, every 5 days |
    | `ave_prog__0006_002.nc` | 5.73 MB | Diagnostics set in `diag_table`: time averages of `u`, `v`, `h`, `e`, every 5 days |
    | `ave_prog__0007_002.nc` | 5.73 MB | Diagnostics set in `diag_table`: time averages of `u`, `v`, `h`, `e`, every 5 days |
    | `ave_prog__0008_002.nc` | 5.73 MB | Diagnostics set in `diag_table`: time averages of `u`, `v`, `h`, `e`, every 5 days |
    | `ave_prog__0009_001.nc` | 5.73 MB | Diagnostics set in `diag_table`: time averages of `u`, `v`, `h`, `e`, every 5 days |
    | `ave_prog__0010_001.nc` | 5.73 MB | Diagnostics set in `diag_table`: time averages of `u`, `v`, `h`, `e`, every 5 days |
    | `cont__0001_003.nc` | 2.13 MB | Diagnostics set in `diag_table`: time averages of `uh`, `vh`, every 5 days |
    | `cont__0002_003.nc` | 2.13 MB | Diagnostics set in `diag_table`: time averages of `uh`, `vh`, every 5 days |
    | `cont__0003_003.nc` | 2.13 MB | Diagnostics set in `diag_table`: time averages of `uh`, `vh`, every 5 days |
    | `cont__0004_003.nc` | 2.13 MB | Diagnostics set in `diag_table`: time averages of `uh`, `vh`, every 5 days |
    | `cont__0005_002.nc` | 2.13 MB | Diagnostics set in `diag_table`: time averages of `uh`, `vh`, every 5 days |
    | `cont__0006_002.nc` | 2.13 MB | Diagnostics set in `diag_table`: time averages of `uh`, `vh`, every 5 days |
    | `cont__0007_002.nc` | 2.13 MB | Diagnostics set in `diag_table`: time averages of `uh`, `vh`, every 5 days |
    | `cont__0008_002.nc` | 2.13 MB | Diagnostics set in `diag_table`: time averages of `uh`, `vh`, every 5 days |
    | `cont__0009_001.nc` | 2.13 MB | Diagnostics set in `diag_table`: time averages of `uh`, `vh`, every 5 days |
    | `cont__0010_001.nc` | 2.13 MB | Diagnostics set in `diag_table`: time averages of `uh`, `vh`, every 5 days |
    | `ocean.stats.nc` | 0.53 MB | Domain totals at each energy-save time (energy, mass, heat, salt, maximum CFL); the netCDF form of `ocean.stats` |
    | `ocean_geometry.nc` | 0.35 MB | Static grid: coordinates, cell sizes and areas, bottom depth `D`, Coriolis parameter, land mask |
    | `prog__0001_006.nc` | 5.72 MB | Diagnostics set in `diag_table`: snapshots of `u`, `v`, `h`, `e`, every 5 days |
    | `prog__0002_006.nc` | 5.72 MB | Diagnostics set in `diag_table`: snapshots of `u`, `v`, `h`, `e`, every 5 days |
    | `prog__0003_006.nc` | 5.72 MB | Diagnostics set in `diag_table`: snapshots of `u`, `v`, `h`, `e`, every 5 days |
    | `prog__0004_006.nc` | 5.72 MB | Diagnostics set in `diag_table`: snapshots of `u`, `v`, `h`, `e`, every 5 days |
    | `prog__0005_005.nc` | 5.72 MB | Diagnostics set in `diag_table`: snapshots of `u`, `v`, `h`, `e`, every 5 days |
    | `prog__0006_005.nc` | 5.72 MB | Diagnostics set in `diag_table`: snapshots of `u`, `v`, `h`, `e`, every 5 days |
    | `prog__0007_005.nc` | 5.72 MB | Diagnostics set in `diag_table`: snapshots of `u`, `v`, `h`, `e`, every 5 days |
    | `prog__0008_005.nc` | 5.72 MB | Diagnostics set in `diag_table`: snapshots of `u`, `v`, `h`, `e`, every 5 days |
    | `prog__0009_004.nc` | 5.72 MB | Diagnostics set in `diag_table`: snapshots of `u`, `v`, `h`, `e`, every 5 days |
    | `prog__0010_004.nc` | 5.72 MB | Diagnostics set in `diag_table`: snapshots of `u`, `v`, `h`, `e`, every 5 days |

