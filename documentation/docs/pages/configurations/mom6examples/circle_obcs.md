# circle_obcs

!!! success "Run status: :white_check_mark: ran successfully"
    Tested on 2026-12-02 with `access-om3/2026.11.000` (`mom6-solo`): 2 cores, walltime used 00:00:12, 0.01 SU. Details further down this page.


!!! abstract "Description (as on the Overview)"
    - **Grid:** 25 x 25 points, 10 layers/levels (`GRID_CONFIG = cartesian`)
    - **Vertical coordinate:** layer mode (no regridding)
    - **Topography:** `TOPO_CONFIG = flat`
    - **Surface forcing:** `WIND_CONFIG = zero`, `BUOY_CONFIG = zero`
    - **Run length:** 0.0833333 days

    Read from this run's `MOM_parameter_doc.all`. Source: [upstream](https://github.com/NOAA-GFDL/MOM6-examples/tree/c1730b8efe16cf7f12fc8db588115cae50f3e802/ocean_only/circle_obcs).

Configuration files: [`ocean_only/circle_obcs`](https://github.com/NOAA-GFDL/MOM6-examples/tree/c1730b8efe16cf7f12fc8db588115cae50f3e802/ocean_only/circle_obcs) in NOAA-GFDL/MOM6-examples, at commit [`c1730b8e`](https://github.com/NOAA-GFDL/MOM6-examples/commit/c1730b8efe16cf7f12fc8db588115cae50f3e802): the version this run used. (The model itself is the `mom6-solo` listed under [Provenance](#provenance).)

## Run it yourself

From a Gadi **login node** (membership of NCI project `vk83` needed):

```bash
PROJECT=<your-project> bash circle_obcs.sh
```

where `circle_obcs.sh` is the script below (click to expand; copy button top-right). It is exactly the script that produced the results on this page.

??? example "circle_obcs.sh"
    ```bash
    --8<-- "tested-configs/run_scripts/circle_obcs.sh"
    ```

## What we got

Last lines of `ocean.stats`:

```text
    15,       0.500,     0, En 5.0615661833781763E-03, CFL  0.00323, SL -8.5100E-02, Mass 6.18512E+15, Me  4.34E-03
    30,       1.000,     0, En 4.4003105693290996E-03, CFL  0.00686, SL  5.7894E-03, Mass 6.18606E+15, Me  1.51E-04
    45,       1.500,     0, En 4.3803641547071337E-03, CFL  0.00926, SL  4.5783E-03, Mass 6.18605E+15, Me -2.02E-06
    60,       2.000,     0, En 4.3567986453925392E-03, CFL  0.01050, SL  4.2954E-03, Mass 6.18604E+15, Me -4.72E-07
```

Compared with the previous tested release, `access-om3/2026.05.004` (tested 2026-11-04): `ocean.stats` is **identical**, bit for bit, so the answers did not change.

## Domain, forcing and output

Made by running the notebook [`explore_run.ipynb`](https://github.com/ACCESS-Community-Hub/access-idealised-configs/blob/main/tested-configs/notebooks/explore_run.ipynb) on this run's output folder; it only plots files MOM6 wrote during the run. **[See the notebook with its code](../notebooks/circle_obcs.md)**.

### Set-up


Values from this run's `MOM_parameter_doc.all`:

| Parameter | Value |
|---|---|
| `NIGLOBAL` | `25` |
| `NJGLOBAL` | `25` |
| `NK` | `10` |
| `GRID_CONFIG` | `cartesian` |
| `TOPO_CONFIG` | `flat` |
| `REENTRANT_X` | `False` |
| `REENTRANT_Y` | `False` |
| `USE_REGRIDDING` | `False` |
| `ENABLE_THERMODYNAMICS` | `False` |
| `THICKNESS_CONFIG` | `circle_obcs` |
| `WIND_CONFIG` | `zero` |
| `BUOY_CONFIG` | `zero` |
| `ICE_SHELF` | `False` |
| `DT` | `120.0` |
| `DT_THERM` | `120.0` |
| `DAYMAX` | `2.0` |


### Domain and bottom depth


Grid: 25 x 25 points (`GRID_CONFIG = cartesian`), x from 2 to 98 kilometers, y from 2 to 98 kilometers. Bottom depth `D` from 600 to 600 m (`TOPO_CONFIG = flat`).



    
![png](../../../assets/tested-configs/notebooks/circle_obcs/notebook_8_1.png)
    


### Initial state


`h` from `GOLD_IC.nc`, which MOM6 writes with the initial state.



    
![png](../../../assets/tested-configs/notebooks/circle_obcs/notebook_10_1.png)
    


### Surface forcing


No surface forcing is saved in this run's diagnostics. The forcing is set by `WIND_CONFIG = zero` and `BUOY_CONFIG = zero` (see the MOM6 documentation for these options).


### Energy and stability through the run


    
![png](../../../assets/tested-configs/notebooks/circle_obcs/notebook_14_0.png)
    



From `ocean.stats.nc`: 5 records; time axis in hours.


### Final state


`h` at the last record of `prog.nc` (snapshot).



    
![png](../../../assets/tested-configs/notebooks/circle_obcs/notebook_16_1.png)

## Parameters compared with the reference

<span class="chip a">A</span> GFDL's file in MOM6-examples (`c1730b8e`): [`MOM_parameter_doc.all`](https://github.com/NOAA-GFDL/MOM6-examples/blob/c1730b8efe16cf7f12fc8db588115cae50f3e802/ocean_only/circle_obcs/MOM_parameter_doc.all)  
<span class="chip b">B</span> this run: [`MOM_parameter_doc.all`](../parameters/circle_obcs.md) in the run's output, `/scratch/<your-project>/$USER/mom6-examples/archive/circle_obcs/output000/MOM_parameter_doc.all` when you run the script

**0** parameter values differ; **6** parameters exist only in this run's MOM6 version and **0** only in the reference (new, removed or renamed parameters). Values are compared ignoring quotes, case and number formatting. Parameter names link to a search of the MOM6 source; reference values link to their line on GitHub and this run's line numbers to its file.

??? note "Parameters in only one of the two files (6)"
    <table class="diff" markdown="1"><thead><tr><th>Parameter</th><th>Units</th><th>A: reference</th><th>B: this run</th></tr></thead><tbody markdown="1"><tr class="mod"><td colspan="4">MOM_boundary_update</td></tr><tr class="param" markdown="1"><td><a href="https://github.com/mom-ocean/MOM6/search?q=USE_FILE_OBC" target="_blank" rel="noopener">USE_FILE_OBC</a></td><td class="units">Boolean</td><td class="val a unset" data-label="A: reference">(not in this version)</td><td class="val b" data-label="B: this run" markdown="span">False [line 523](../parameters/circle_obcs.md#L523){.ln}</td></tr><tr class="mod"><td colspan="4">MOM_PressureForce_FV</td></tr><tr class="param" markdown="1"><td><a href="https://github.com/mom-ocean/MOM6/search?q=RHO_PGF_REF_BUG" target="_blank" rel="noopener">RHO_PGF_REF_BUG</a></td><td class="units">Boolean</td><td class="val a unset" data-label="A: reference">(not in this version)</td><td class="val b" data-label="B: this run" markdown="span">True [line 1059](../parameters/circle_obcs.md#L1059){.ln}</td></tr><tr class="mod"><td colspan="4">MOM_restart</td></tr><tr class="param" markdown="1"><td><a href="https://github.com/mom-ocean/MOM6/search?q=RESTART_STAGGERED_CHECKSUMS_BUG" target="_blank" rel="noopener">RESTART_STAGGERED_CHECKSUMS_BUG</a></td><td class="units">Boolean</td><td class="val a unset" data-label="A: reference">(not in this version)</td><td class="val b" data-label="B: this run" markdown="span">True [line 451](../parameters/circle_obcs.md#L451){.ln}</td></tr><tr class="mod"><td colspan="4">MOM_tracer_flow_control</td></tr><tr class="param" markdown="1"><td><a href="https://github.com/mom-ocean/MOM6/search?q=USE_FILE_DYES" target="_blank" rel="noopener">USE_FILE_DYES</a></td><td class="units">Boolean</td><td class="val a unset" data-label="A: reference">(not in this version)</td><td class="val b" data-label="B: this run" markdown="span">False [line 480](../parameters/circle_obcs.md#L480){.ln}</td></tr><tr class="mod"><td colspan="4">MOM_vert_friction</td></tr><tr class="param" markdown="1"><td><a href="https://github.com/mom-ocean/MOM6/search?q=CFL_REPORT_FOLLOW" target="_blank" rel="noopener">CFL_REPORT_FOLLOW</a></td><td class="units">Boolean</td><td class="val a unset" data-label="A: reference">(not in this version)</td><td class="val b" data-label="B: this run" markdown="span">False [line 1254](../parameters/circle_obcs.md#L1254){.ln}</td></tr><tr class="param" markdown="1"><td><a href="https://github.com/mom-ocean/MOM6/search?q=VERTVISC_OBC_STRESS_BUG" target="_blank" rel="noopener">VERTVISC_OBC_STRESS_BUG</a></td><td class="units">Boolean</td><td class="val a unset" data-label="A: reference">(not in this version)</td><td class="val b" data-label="B: this run" markdown="span">True [line 1215](../parameters/circle_obcs.md#L1215){.ln}</td></tr></tbody></table>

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
| PBS Job Id | `185718539.gadi-pbs` |
| PBS Exit Status | `0` |
| PBS Service Units | `0.01` |
| PBS NCPUs Requested | `2` |
| PBS Walltime Used | `00:00:12` |
| PBS Memory Used | `1.17GB` |

This example needs no input files: grid, bathymetry, initial state and forcing are all set analytically in `MOM_input`.

??? info "Run-time environment (selected variables from payu's `env.yaml`)"
    | Variable | Value |
    |---|---|
    | `LD_LIBRARY_PATH` | `/apps/openmpi/4.1.7/lib:/apps/openmpi/4.1.7/lib/profilers` |
    | `LOADEDMODULES` | `openmpi/4.1.7:access3-share/2026.03.004-4lwyvn5:access-cice/CICE6.6.3-2026.11.0-vyg4k3r:access-mocsy/2025.07.002-a4hpk6v:access-generic-tracers/2026.10.000-isy5g3g:access-mom6/2026.11.000-waepi33:access-ww3/2026.03.002-hmsubz2:access3/2026.03.004-jv62ykk:access-om3/2026.11.000:pbs` |
    | `OMPI_MCA_orte_tmpdir_base` | `/jobfs/185718539.gadi-pbs` |
    | `PAYU_TELEMETRY_ENV_VERSION` | `1.3.6_1` |
    | `PBS_NCI_NCPUS_PER_NODE` | `104` |
    | `PBS_NCPUS` | `2` |
    | `PBS_QUEUE` | `normalsr-exec` |

??? info "payu config.yaml written by the script"
    ```yaml
    # payu configuration for MOM6-examples/ocean_only/circle_obcs (written by circle_obcs.sh)
    project: tm70
    queue: normalsr          # mom6-solo is compiled for Sapphire Rapids nodes
    ncpus: 2
    walltime: 00:30:00
    jobname: circle_obcs
    experiment: circle_obcs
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
    | `GOLD_IC.nc` | 1.33 MB | Initial state written by MOM6 at the start of the run |
    | `Vertical_coordinate.nc` | 0.00 MB | The vertical coordinate: target values of the layers or levels |
    | `ocean.stats.nc` | 0.00 MB | Domain totals at each energy-save time (energy, mass, heat, salt, maximum CFL); the netCDF form of `ocean.stats` |
    | `ocean_geometry.nc` | 0.14 MB | Static grid: coordinates, cell sizes and areas, bottom depth `D`, Coriolis parameter, land mask |
    | `prog.nc` | 7.79 MB | Diagnostics set in `diag_table`: snapshots of `u`, `v`, `h`, `e`, every 2 minutes |

