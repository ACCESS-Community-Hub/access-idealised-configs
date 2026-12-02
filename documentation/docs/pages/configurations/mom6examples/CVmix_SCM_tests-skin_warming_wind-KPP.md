# CVmix_SCM_tests / skin_warming_wind / KPP

!!! success "Run status: :white_check_mark: ran successfully"
    Tested on 2026-12-02 with `access-om3/2026.11.000` (`mom6-solo`): 1 cores, walltime used 00:00:14, 0.01 SU. Details further down this page.


!!! abstract "Description (as on the Overview)"
    - **Grid:** 2 x 2 points, 400 layers/levels (`GRID_CONFIG = cartesian`)
    - **Vertical coordinate:** `Z*`
    - **Topography:** `TOPO_CONFIG = flat`
    - **Surface forcing:** `WIND_CONFIG = const`, `BUOY_CONFIG = const`
    - **Run length:** 5 days

    Read from this run's `MOM_parameter_doc.all`. Source: [upstream](https://github.com/NOAA-GFDL/MOM6-examples/tree/c1730b8efe16cf7f12fc8db588115cae50f3e802/ocean_only/CVmix_SCM_tests/skin_warming_wind/KPP), [README](https://github.com/NOAA-GFDL/MOM6-examples/blob/c1730b8efe16cf7f12fc8db588115cae50f3e802/ocean_only/CVmix_SCM_tests/README.md).

Configuration files: [`ocean_only/CVmix_SCM_tests/skin_warming_wind/KPP`](https://github.com/NOAA-GFDL/MOM6-examples/tree/c1730b8efe16cf7f12fc8db588115cae50f3e802/ocean_only/CVmix_SCM_tests/skin_warming_wind/KPP) in NOAA-GFDL/MOM6-examples, at commit [`c1730b8e`](https://github.com/NOAA-GFDL/MOM6-examples/commit/c1730b8efe16cf7f12fc8db588115cae50f3e802): the version this run used. (The model itself is the `mom6-solo` listed under [Provenance](#provenance).)

## Run it yourself

From a Gadi **login node** (membership of NCI project `vk83` needed):

```bash
PROJECT=<your-project> bash CVmix_SCM_tests-skin_warming_wind-KPP.sh
```

where `CVmix_SCM_tests-skin_warming_wind-KPP.sh` is the script below (click to expand; copy button top-right). It is exactly the script that produced the results on this page.

??? example "CVmix_SCM_tests-skin_warming_wind-KPP.sh"
    ```bash
    --8<-- "tested-configs/run_scripts/CVmix_SCM_tests-skin_warming_wind-KPP.sh"
    ```

## What we got

Last lines of `ocean.stats`:

```text
   306,       4.250,     0, En 9.7575278939496650E-05, CFL  0.00071, SL -3.4106E-13, M 1.98264E+16, S 35.0000, T 15.0230, Me  0.00E+00, Se  0.00E+00, Te  1.38E-16
   324,       4.500,     0, En 9.5091550583126157E-05, CFL  0.00117, SL -3.4106E-13, M 1.98264E+16, S 35.0000, T 15.0243, Me  0.00E+00, Se  0.00E+00, Te  3.45E-15
   342,       4.750,     0, En 1.8443527074206846E-04, CFL  0.00104, SL -3.4106E-13, M 1.98264E+16, S 35.0000, T 15.0257, Me  0.00E+00, Se  0.00E+00, Te  1.38E-16
   360,       5.000,     0, En 8.7597941449551694E-05, CFL  0.00074, SL -3.4106E-13, M 1.98264E+16, S 35.0000, T 15.0271, Me  0.00E+00, Se  6.46E-15, Te  1.38E-16
```

Compared with the previous tested release, `access-om3/2026.05.004` (tested 2026-11-04): `ocean.stats` is **identical**, bit for bit, so the answers did not change.

## Domain, forcing and output

Made by running the notebook [`explore_run.ipynb`](https://github.com/ACCESS-Community-Hub/access-idealised-configs/blob/main/tested-configs/notebooks/explore_run.ipynb) on this run's output folder; it only plots files MOM6 wrote during the run. **[See the notebook with its code](../notebooks/CVmix_SCM_tests-skin_warming_wind-KPP.md)**.

### Set-up


Values from this run's `MOM_parameter_doc.all`:

| Parameter | Value |
|---|---|
| `NIGLOBAL` | `2` |
| `NJGLOBAL` | `2` |
| `NK` | `400` |
| `GRID_CONFIG` | `cartesian` |
| `TOPO_CONFIG` | `flat` |
| `REENTRANT_X` | `True` |
| `REENTRANT_Y` | `True` |
| `USE_REGRIDDING` | `True` |
| `REGRIDDING_COORDINATE_MODE` | `Z*` |
| `ENABLE_THERMODYNAMICS` | `True` |
| `EQN_OF_STATE` | `LINEAR` |
| `THICKNESS_CONFIG` | `coord` |
| `TS_CONFIG` | `SCM_CVMix_tests` |
| `WIND_CONFIG` | `const` |
| `BUOY_CONFIG` | `const` |
| `ICE_SHELF` | `False` |
| `DT` | `1200.0` |
| `DT_THERM` | `1200.0` |
| `DAYMAX` | `5.0` |


### Domain and bottom depth


Grid: 2 x 2 points (`GRID_CONFIG = cartesian`), x from 0.5 to 1.5 degrees_east, y from 28.336 to 29.336 degrees_north. Bottom depth `D` from 400 to 400 m (`TOPO_CONFIG = flat`).



    
![png](../../../assets/tested-configs/notebooks/CVmix_SCM_tests-skin_warming_wind-KPP/notebook_8_1.png)
    


### Initial state


`eta` from `MOM_IC.nc`, which MOM6 writes with the initial state.



    
![png](../../../assets/tested-configs/notebooks/CVmix_SCM_tests-skin_warming_wind-KPP/notebook_10_1.png)
    


### Surface forcing


Time-mean of the surface forcing saved in the diagnostics: `taux` (Zonal surface stress from ocean interactions with atmos and ice, from `surffluxes.nc`), `net_heat_surface` (Surface ocean heat flux from SW+LW+lat+sens+mass transfer+frazil+restore+seaice_melt_heat or flux adjustments, from `surffluxes.nc`).



    
![png](../../../assets/tested-configs/notebooks/CVmix_SCM_tests-skin_warming_wind-KPP/notebook_12_1.png)
    



    
![png](../../../assets/tested-configs/notebooks/CVmix_SCM_tests-skin_warming_wind-KPP/notebook_12_2.png)
    


### Energy and stability through the run


    
![png](../../../assets/tested-configs/notebooks/CVmix_SCM_tests-skin_warming_wind-KPP/notebook_14_0.png)
    



From `ocean.stats.nc`: 21 records; time axis in days.


### Final state


`Kd_interface` at the last record of `visc.nc` (average over the last output interval).



    
![png](../../../assets/tested-configs/notebooks/CVmix_SCM_tests-skin_warming_wind-KPP/notebook_16_1.png)

## Parameters compared with the reference

<span class="chip a">A</span> GFDL's file in MOM6-examples (`c1730b8e`): [`MOM_parameter_doc.all`](https://github.com/NOAA-GFDL/MOM6-examples/blob/c1730b8efe16cf7f12fc8db588115cae50f3e802/ocean_only/CVmix_SCM_tests/skin_warming_wind/KPP/MOM_parameter_doc.all)  
<span class="chip b">B</span> this run: [`MOM_parameter_doc.all`](../parameters/CVmix_SCM_tests-skin_warming_wind-KPP.md) in the run's output, `/scratch/<your-project>/$USER/mom6-examples/archive/CVmix_SCM_tests-skin_warming_wind-KPP/output000/MOM_parameter_doc.all` when you run the script

**0** parameter values differ; **6** parameters exist only in this run's MOM6 version and **0** only in the reference (new, removed or renamed parameters). Values are compared ignoring quotes, case and number formatting. Parameter names link to a search of the MOM6 source; reference values link to their line on GitHub and this run's line numbers to its file.

??? note "Parameters in only one of the two files (6)"
    <table class="diff" markdown="1"><thead><tr><th>Parameter</th><th>Units</th><th>A: reference</th><th>B: this run</th></tr></thead><tbody markdown="1"><tr class="mod"><td colspan="4">MOM</td></tr><tr class="param" markdown="1"><td><a href="https://github.com/mom-ocean/MOM6/search?q=NONBLOCKING_P_SURF_BUG" target="_blank" rel="noopener">NONBLOCKING_P_SURF_BUG</a></td><td class="units">Boolean</td><td class="val a unset" data-label="A: reference">(not in this version)</td><td class="val b" data-label="B: this run" markdown="span">True [line 140](../parameters/CVmix_SCM_tests-skin_warming_wind-KPP.md#L140){.ln}</td></tr><tr class="mod"><td colspan="4">MOM_hor_visc</td></tr><tr class="param" markdown="1"><td><a href="https://github.com/mom-ocean/MOM6/search?q=OBC_SPECIFIED_STRAIN_BUG" target="_blank" rel="noopener">OBC_SPECIFIED_STRAIN_BUG</a></td><td class="units">Boolean</td><td class="val a unset" data-label="A: reference">(not in this version)</td><td class="val b" data-label="B: this run" markdown="span">True [line 1175](../parameters/CVmix_SCM_tests-skin_warming_wind-KPP.md#L1175){.ln}</td></tr><tr class="mod"><td colspan="4">MOM_PressureForce_FV</td></tr><tr class="param" markdown="1"><td><a href="https://github.com/mom-ocean/MOM6/search?q=RHO_PGF_REF_BUG" target="_blank" rel="noopener">RHO_PGF_REF_BUG</a></td><td class="units">Boolean</td><td class="val a unset" data-label="A: reference">(not in this version)</td><td class="val b" data-label="B: this run" markdown="span">True [line 1098](../parameters/CVmix_SCM_tests-skin_warming_wind-KPP.md#L1098){.ln}</td></tr><tr class="mod"><td colspan="4">MOM_restart</td></tr><tr class="param" markdown="1"><td><a href="https://github.com/mom-ocean/MOM6/search?q=RESTART_STAGGERED_CHECKSUMS_BUG" target="_blank" rel="noopener">RESTART_STAGGERED_CHECKSUMS_BUG</a></td><td class="units">Boolean</td><td class="val a unset" data-label="A: reference">(not in this version)</td><td class="val b" data-label="B: this run" markdown="span">True [line 411](../parameters/CVmix_SCM_tests-skin_warming_wind-KPP.md#L411){.ln}</td></tr><tr class="mod"><td colspan="4">MOM_tracer_flow_control</td></tr><tr class="param" markdown="1"><td><a href="https://github.com/mom-ocean/MOM6/search?q=USE_FILE_DYES" target="_blank" rel="noopener">USE_FILE_DYES</a></td><td class="units">Boolean</td><td class="val a unset" data-label="A: reference">(not in this version)</td><td class="val b" data-label="B: this run" markdown="span">False [line 437](../parameters/CVmix_SCM_tests-skin_warming_wind-KPP.md#L437){.ln}</td></tr><tr class="mod"><td colspan="4">MOM_vert_friction</td></tr><tr class="param" markdown="1"><td><a href="https://github.com/mom-ocean/MOM6/search?q=CFL_REPORT_FOLLOW" target="_blank" rel="noopener">CFL_REPORT_FOLLOW</a></td><td class="units">Boolean</td><td class="val a unset" data-label="A: reference">(not in this version)</td><td class="val b" data-label="B: this run" markdown="span">False [line 1225](../parameters/CVmix_SCM_tests-skin_warming_wind-KPP.md#L1225){.ln}</td></tr></tbody></table>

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
| PBS Job Id | `185718716.gadi-pbs` |
| PBS Exit Status | `0` |
| PBS Service Units | `0.01` |
| PBS NCPUs Requested | `1` |
| PBS Walltime Used | `00:00:14` |
| PBS Memory Used | `1.17GB` |

This example needs no input files: grid, bathymetry, initial state and forcing are all set analytically in `MOM_input`.

??? info "Run-time environment (selected variables from payu's `env.yaml`)"
    | Variable | Value |
    |---|---|
    | `LD_LIBRARY_PATH` | `/apps/openmpi/4.1.7/lib:/apps/openmpi/4.1.7/lib/profilers` |
    | `LOADEDMODULES` | `openmpi/4.1.7:access3-share/2026.03.004-4lwyvn5:access-cice/CICE6.6.3-2026.11.0-vyg4k3r:access-mocsy/2025.07.002-a4hpk6v:access-generic-tracers/2026.10.000-isy5g3g:access-mom6/2026.11.000-waepi33:access-ww3/2026.03.002-hmsubz2:access3/2026.03.004-jv62ykk:access-om3/2026.11.000:pbs` |
    | `OMPI_MCA_orte_tmpdir_base` | `/jobfs/185718716.gadi-pbs` |
    | `PAYU_TELEMETRY_ENV_VERSION` | `1.3.6_1` |
    | `PBS_NCI_NCPUS_PER_NODE` | `104` |
    | `PBS_NCPUS` | `1` |
    | `PBS_QUEUE` | `normalsr-exec` |

??? info "payu config.yaml written by the script"
    ```yaml
    # payu configuration for MOM6-examples/ocean_only/CVmix_SCM_tests/skin_warming_wind/KPP (written by CVmix_SCM_tests-skin_warming_wind-KPP.sh)
    project: tm70
    queue: normalsr          # mom6-solo is compiled for Sapphire Rapids nodes
    ncpus: 1
    walltime: 00:30:00
    jobname: CVmix_SCM_tests-skin_warming_wind-KPP
    experiment: CVmix_SCM_tests-skin_warming_wind-KPP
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
    | `MOM_IC.nc` | 0.14 MB | Initial state written by MOM6 at the start of the run |
    | `Vertical_coordinate.nc` | 0.01 MB | The vertical coordinate: target values of the layers or levels |
    | `ocean.stats.nc` | 0.28 MB | Domain totals at each energy-save time (energy, mass, heat, salt, maximum CFL); the netCDF form of `ocean.stats` |
    | `ocean_geometry.nc` | 0.02 MB | Static grid: coordinates, cell sizes and areas, bottom depth `D`, Coriolis parameter, land mask |
    | `prog.nc` | 3.10 MB | Diagnostics set in `diag_table`: snapshots of `u`, `v`, `h`, `e`, `temp`, `salt`, every 2 hours |
    | `prog_z.nc` | 1.95 MB | Diagnostics set in `diag_table`: snapshots of `u`, `v`, `temp`, `salt`, every 2 hours |
    | `surffluxes.nc` | 0.04 MB | Diagnostics set in `diag_table`: time averages of `taux`, `tauy`, `ustar`, `PRCmE`, `evap`, `precip`, `fprec`, `lprec` and 3 more, every 2 hours |
    | `visc.nc` | 6.97 MB | Diagnostics set in `diag_table`: time averages of `Kd_interface`, `KPP_uStar`, `KPP_buoyFlux`, `KPP_QminusSW`, `KPP_netSalt`, `KPP_OBLdepth`, `KPP_sigma`, `KPP_BulkRi` and 19 more, every 2 hours |

