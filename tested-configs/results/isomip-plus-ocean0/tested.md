!!! success "Tested: this configuration runs"
    Ran on Gadi on 2026-12-02 with `access-om3/2026.11.000` (`mom6-solo`) and `payu/1.3.6_1`: 48 cores, walltime used 00:05:38, 9.01 SU.

### What we got

Last lines of `ocean.stats`:

```text
 10755,      89.625,     0, En 2.6756257717285356E-04, CFL  0.09252, SL  0.0000E+00, M 1.33984E+16, S 34.2592, T -0.3998, Me -1.07E-14, Se  3.34E-05, Te  1.04E-04
 10770,      89.750,     0, En 2.6784666631503800E-04, CFL  0.09252, SL  0.0000E+00, M 1.33984E+16, S 34.2592, T -0.3998, Me -1.07E-14, Se  3.34E-05, Te  1.04E-04
 10785,      89.875,     0, En 2.6813036936779785E-04, CFL  0.09252, SL  0.0000E+00, M 1.33984E+16, S 34.2592, T -0.3998, Me -1.07E-14, Se  3.33E-05, Te  1.04E-04
 10800,      90.000,     0, En 2.6842629310988092E-04, CFL  0.09253, SL  0.0000E+00, M 1.33984E+16, S 34.2592, T -0.3998, Me -1.07E-14, Se  3.33E-05, Te  1.04E-04
```

Compared with the previous tested release, `access-om3/2026.05.004` (tested 2026-11-04): `ocean.stats` **differs**, so the answers changed. Last line before and after:

```text
10800,      90.000,     0, En 2.6839108612804527E-04, CFL  0.09253, SL  0.0000E+00, M 1.33984E+16, S 34.2592, T -0.3998, Me -1.06E-14, Se  3.33E-05, Te  1.04E-04
10800,      90.000,     0, En 2.6842629310988092E-04, CFL  0.09253, SL  0.0000E+00, M 1.33984E+16, S 34.2592, T -0.3998, Me -1.07E-14, Se  3.33E-05, Te  1.04E-04
```

### Domain, forcing and output

Made by running the notebook [`explore_run.ipynb`](https://github.com/ACCESS-Community-Hub/access-idealised-configs/blob/main/tested-configs/notebooks/explore_run.ipynb) on this run's output folder; it only plots files MOM6 wrote during the run. **[See the notebook with its code](notebooks/isomip-plus-ocean0.md)**.

#### Set-up


Values from this run's `MOM_parameter_doc.all`:

| Parameter | Value |
|---|---|
| `NIGLOBAL` | `240` |
| `NJGLOBAL` | `40` |
| `NK` | `36` |
| `GRID_CONFIG` | `cartesian` |
| `TOPO_CONFIG` | `ISOMIP` |
| `REENTRANT_X` | `False` |
| `REENTRANT_Y` | `False` |
| `USE_REGRIDDING` | `True` |
| `REGRIDDING_COORDINATE_MODE` | `SIGMA_SHELF_ZSTAR` |
| `ENABLE_THERMODYNAMICS` | `True` |
| `EQN_OF_STATE` | `LINEAR` |
| `THICKNESS_CONFIG` | `ISOMIP` |
| `TS_CONFIG` | `ISOMIP` |
| `WIND_CONFIG` | `zero` |
| `BUOY_CONFIG` | `NONE` |
| `ICE_SHELF` | `True` |
| `DT` | `720.0` |
| `DT_THERM` | `720.0` |
| `DAYMAX` | `90.0` |


#### Domain and bottom depth


Grid: 240 x 40 points (`GRID_CONFIG = cartesian`), x from 321 to 799 kilometers, y from 1 to 79 kilometers. Bottom depth `D` from 104.607 to 720 m (`TOPO_CONFIG = ISOMIP`).



    
![png](../../assets/tested-configs/notebooks/isomip-plus-ocean0/notebook_8_1.png)
    


#### Initial state


MOM6 did not write an initial-state file for this run (it does when `SAVE_INITIAL_CONDS = True`), so the initial state is not shown here; see the run's `MOM_parameter_doc.all` (`THICKNESS_CONFIG = ISOMIP`, `TS_CONFIG = ISOMIP`).


#### Surface forcing


Time-mean of the surface forcing saved in the diagnostics: `PRCmE` (Net surface water flux (precip+melt+lrunoff+srunoff+ice calving-evap), from `forcing.nc`), `ustar` (Surface friction velocity = [(gustiness + tau_magnitude)/rho0]^(1/2), from `forcing.nc`).



    
![png](../../assets/tested-configs/notebooks/isomip-plus-ocean0/notebook_12_1.png)
    



    
![png](../../assets/tested-configs/notebooks/isomip-plus-ocean0/notebook_12_2.png)
    


#### Energy and stability through the run


    
![png](../../assets/tested-configs/notebooks/isomip-plus-ocean0/notebook_14_0.png)
    



From `ocean.stats.nc`: 721 records; time axis in days.


#### Final state


`PRCmE` at the last record of `forcing.nc` (snapshot).



    
![png](../../assets/tested-configs/notebooks/isomip-plus-ocean0/notebook_16_1.png)

### Parameters compared with the reference

<span class="chip a">A</span> Claire Yung's own run (`3b86dc0b`): [`MOM_parameter_doc.all`](https://github.com/claireyung/isomip-test-mom6-for-iom3-configs/blob/3b86dc0bcb4b7a38156bdb3b94952fe47bb51887/docs/MOM_parameter_doc.all)  
<span class="chip b">B</span> this run: [`MOM_parameter_doc.all`](parameters/isomip-plus-ocean0.md) in the run's output, `/scratch/<your-project>/$USER/mom6/archive/isomip-plus-ocean0/output000/MOM_parameter_doc.all` when you run the script

**2** parameter values differ; **22** parameters exist only in this run's MOM6 version and **1** only in the reference (new, removed or renamed parameters). Values are compared ignoring quotes, case and number formatting. Parameter names link to a search of the MOM6 source; reference values link to their line on GitHub and this run's line numbers to its file.

<table class="diff" markdown="1"><thead><tr><th>Parameter</th><th>Units</th><th>A: reference</th><th>B: this run</th></tr></thead><tbody markdown="1"><tr class="mod"><td colspan="4">MOM_IS_diag_mediator</td></tr><tr class="param" markdown="1"><td><a href="https://github.com/mom-ocean/MOM6/search?q=DIAG_MISVAL" target="_blank" rel="noopener">DIAG_MISVAL</a></td><td class="units">various</td><td class="val a" data-label="A: reference"><a href="https://github.com/claireyung/isomip-test-mom6-for-iom3-configs/blob/3b86dc0bcb4b7a38156bdb3b94952fe47bb51887/docs/MOM_parameter_doc.all#L910" target="_blank" rel="noopener">1.0E+20</a></td><td class="val b" data-label="B: this run" markdown="span">-1.0E+34 [line 673](parameters/isomip-plus-ocean0.md#L673){.ln}</td></tr><tr class="mod"><td colspan="4">MOM_set_visc</td></tr><tr class="param" markdown="1"><td><a href="https://github.com/mom-ocean/MOM6/search?q=SET_VISC_ANSWER_DATE" target="_blank" rel="noopener">SET_VISC_ANSWER_DATE</a></td><td class="units"></td><td class="val a" data-label="A: reference"><a href="https://github.com/claireyung/isomip-test-mom6-for-iom3-configs/blob/3b86dc0bcb4b7a38156bdb3b94952fe47bb51887/docs/MOM_parameter_doc.all#L1028" target="_blank" rel="noopener">99991231</a></td><td class="val b" data-label="B: this run" markdown="span">20260703 [line 1081](parameters/isomip-plus-ocean0.md#L1081){.ln}</td></tr></tbody></table>

??? note "Parameters in only one of the two files (23)"
    <table class="diff" markdown="1"><thead><tr><th>Parameter</th><th>Units</th><th>A: reference</th><th>B: this run</th></tr></thead><tbody markdown="1"><tr class="mod"><td colspan="4">MOM</td></tr><tr class="param" markdown="1"><td><a href="https://github.com/mom-ocean/MOM6/search?q=HMIX_SHELF_PROP" target="_blank" rel="noopener">HMIX_SHELF_PROP</a></td><td class="units">m</td><td class="val a unset" data-label="A: reference">(not in this version)</td><td class="val b" data-label="B: this run" markdown="span">1.0 [line 186](parameters/isomip-plus-ocean0.md#L186){.ln}</td></tr><tr class="param" markdown="1"><td><a href="https://github.com/mom-ocean/MOM6/search?q=HMIX_UV_SHELF_PROP" target="_blank" rel="noopener">HMIX_UV_SHELF_PROP</a></td><td class="units">m</td><td class="val a unset" data-label="A: reference">(not in this version)</td><td class="val b" data-label="B: this run" markdown="span">0.0 [line 189](parameters/isomip-plus-ocean0.md#L189){.ln}</td></tr><tr class="param" markdown="1"><td><a href="https://github.com/mom-ocean/MOM6/search?q=NONBLOCKING_P_SURF_BUG" target="_blank" rel="noopener">NONBLOCKING_P_SURF_BUG</a></td><td class="units">Boolean</td><td class="val a unset" data-label="A: reference">(not in this version)</td><td class="val b" data-label="B: this run" markdown="span">True [line 148](parameters/isomip-plus-ocean0.md#L148){.ln}</td></tr><tr class="param" markdown="1"><td><a href="https://github.com/mom-ocean/MOM6/search?q=USE_UH_PARTICLES" target="_blank" rel="noopener">USE_UH_PARTICLES</a></td><td class="units">Boolean</td><td class="val a" data-label="A: reference"><a href="https://github.com/claireyung/isomip-test-mom6-for-iom3-configs/blob/3b86dc0bcb4b7a38156bdb3b94952fe47bb51887/docs/MOM_parameter_doc.all#L181" target="_blank" rel="noopener">False</a></td><td class="val b unset" data-label="B: this run">(not in this version)</td></tr><tr class="mod"><td colspan="4">MOM_barotropic</td></tr><tr class="param" markdown="1"><td><a href="https://github.com/mom-ocean/MOM6/search?q=DTBT_RESTART_BUG" target="_blank" rel="noopener">DTBT_RESTART_BUG</a></td><td class="units">Boolean</td><td class="val a unset" data-label="A: reference">(not in this version)</td><td class="val b" data-label="B: this run" markdown="span">True [line 1632](parameters/isomip-plus-ocean0.md#L1632){.ln}</td></tr><tr class="mod"><td colspan="4">MOM_continuity_PPM</td></tr><tr class="param" markdown="1"><td><a href="https://github.com/mom-ocean/MOM6/search?q=CONT_USE_H_MARG_MIN" target="_blank" rel="noopener">CONT_USE_H_MARG_MIN</a></td><td class="units">Boolean</td><td class="val a unset" data-label="A: reference">(not in this version)</td><td class="val b" data-label="B: this run" markdown="span">False [line 1298](parameters/isomip-plus-ocean0.md#L1298){.ln}</td></tr><tr class="mod"><td colspan="4">MOM_coord_initialization</td></tr><tr class="param" markdown="1"><td><a href="https://github.com/mom-ocean/MOM6/search?q=REGRID_USE_DEPTH_BASED_TIME_FILTER" target="_blank" rel="noopener">REGRID_USE_DEPTH_BASED_TIME_FILTER</a></td><td class="units">Boolean</td><td class="val a unset" data-label="A: reference">(not in this version)</td><td class="val b" data-label="B: this run" markdown="span">True [line 632](parameters/isomip-plus-ocean0.md#L632){.ln}</td></tr><tr class="param" markdown="1"><td><a href="https://github.com/mom-ocean/MOM6/search?q=USE_ADJUST_INTERFACE_MOTION" target="_blank" rel="noopener">USE_ADJUST_INTERFACE_MOTION</a></td><td class="units">Boolean</td><td class="val a unset" data-label="A: reference">(not in this version)</td><td class="val b" data-label="B: this run" markdown="span">True [line 570](parameters/isomip-plus-ocean0.md#L570){.ln}</td></tr><tr class="mod"><td colspan="4">MOM_diabatic_driver</td></tr><tr class="param" markdown="1"><td><a href="https://github.com/mom-ocean/MOM6/search?q=SHELF_FORCING_DEPTH" target="_blank" rel="noopener">SHELF_FORCING_DEPTH</a></td><td class="units">m</td><td class="val a unset" data-label="A: reference">(not in this version)</td><td class="val b" data-label="B: this run" markdown="span">1.0 [line 1787](parameters/isomip-plus-ocean0.md#L1787){.ln}</td></tr><tr class="mod"><td colspan="4">MOM_diag_mediator</td></tr><tr class="param" markdown="1"><td><a href="https://github.com/mom-ocean/MOM6/search?q=NUM_DIAG_DOWNSAMP_LEV" target="_blank" rel="noopener">NUM_DIAG_DOWNSAMP_LEV</a></td><td class="units"></td><td class="val a unset" data-label="A: reference">(not in this version)</td><td class="val b" data-label="B: this run" markdown="span">0 [line 965](parameters/isomip-plus-ocean0.md#L965){.ln}</td></tr><tr class="param" markdown="1"><td><a href="https://github.com/mom-ocean/MOM6/search?q=SYMMETRIC_DOWNSAMPLE_SUMS" target="_blank" rel="noopener">SYMMETRIC_DOWNSAMPLE_SUMS</a></td><td class="units">Boolean</td><td class="val a unset" data-label="A: reference">(not in this version)</td><td class="val b" data-label="B: this run" markdown="span">False [line 959](parameters/isomip-plus-ocean0.md#L959){.ln}</td></tr><tr class="mod"><td colspan="4">MOM_grid_init</td></tr><tr class="param" markdown="1"><td><a href="https://github.com/mom-ocean/MOM6/search?q=READ_MEAN_SEA_LEVEL" target="_blank" rel="noopener">READ_MEAN_SEA_LEVEL</a></td><td class="units">Boolean</td><td class="val a unset" data-label="A: reference">(not in this version)</td><td class="val b" data-label="B: this run" markdown="span">False [line 258](parameters/isomip-plus-ocean0.md#L258){.ln}</td></tr><tr class="mod"><td colspan="4">MOM_hor_visc</td></tr><tr class="param" markdown="1"><td><a href="https://github.com/mom-ocean/MOM6/search?q=OBC_SPECIFIED_STRAIN_BUG" target="_blank" rel="noopener">OBC_SPECIFIED_STRAIN_BUG</a></td><td class="units">Boolean</td><td class="val a unset" data-label="A: reference">(not in this version)</td><td class="val b" data-label="B: this run" markdown="span">True [line 1500](parameters/isomip-plus-ocean0.md#L1500){.ln}</td></tr><tr class="mod"><td colspan="4">MOM_ice_shelf</td></tr><tr class="param" markdown="1"><td><a href="https://github.com/mom-ocean/MOM6/search?q=ICE_SHELF_TIDEAMP_SCALING_FACTOR" target="_blank" rel="noopener">ICE_SHELF_TIDEAMP_SCALING_FACTOR</a></td><td class="units">nondim</td><td class="val a unset" data-label="A: reference">(not in this version)</td><td class="val b" data-label="B: this run" markdown="span">1.0 [line 759](parameters/isomip-plus-ocean0.md#L759){.ln}</td></tr><tr class="param" markdown="1"><td><a href="https://github.com/mom-ocean/MOM6/search?q=ICE_SHELF_USTAR_FROM_VEL_BUGFIX" target="_blank" rel="noopener">ICE_SHELF_USTAR_FROM_VEL_BUGFIX</a></td><td class="units">Boolean</td><td class="val a unset" data-label="A: reference">(not in this version)</td><td class="val b" data-label="B: this run" markdown="span">False [line 750](parameters/isomip-plus-ocean0.md#L750){.ln}</td></tr><tr class="mod"><td colspan="4">MOM_restart</td></tr><tr class="param" markdown="1"><td><a href="https://github.com/mom-ocean/MOM6/search?q=ENSEMBLE_APPENDIX_PREFIX" target="_blank" rel="noopener">ENSEMBLE_APPENDIX_PREFIX</a></td><td class="units"></td><td class="val a unset" data-label="A: reference">(not in this version)</td><td class="val b" data-label="B: this run" markdown="span">&quot;&quot; [line 436](parameters/isomip-plus-ocean0.md#L436){.ln}</td></tr><tr class="param" markdown="1"><td><a href="https://github.com/mom-ocean/MOM6/search?q=MELT_MASK_VARNAME" target="_blank" rel="noopener">MELT_MASK_VARNAME</a></td><td class="units"></td><td class="val a unset" data-label="A: reference">(not in this version)</td><td class="val b" data-label="B: this run" markdown="span">&quot;melt&#95;mask&quot; [line 792](parameters/isomip-plus-ocean0.md#L792){.ln}</td></tr><tr class="param" markdown="1"><td><a href="https://github.com/mom-ocean/MOM6/search?q=RESTART_STAGGERED_CHECKSUMS_BUG" target="_blank" rel="noopener">RESTART_STAGGERED_CHECKSUMS_BUG</a></td><td class="units">Boolean</td><td class="val a unset" data-label="A: reference">(not in this version)</td><td class="val b" data-label="B: this run" markdown="span">True [line 444](parameters/isomip-plus-ocean0.md#L444){.ln}</td></tr><tr class="mod"><td colspan="4">MOM_set_visc</td></tr><tr class="param" markdown="1"><td><a href="https://github.com/mom-ocean/MOM6/search?q=CDRAG_MAP" target="_blank" rel="noopener">CDRAG_MAP</a></td><td class="units">Boolean</td><td class="val a unset" data-label="A: reference">(not in this version)</td><td class="val b" data-label="B: this run" markdown="span">False [line 1115](parameters/isomip-plus-ocean0.md#L1115){.ln}</td></tr><tr class="mod"><td colspan="4">MOM_thickness_diffuse</td></tr><tr class="param" markdown="1"><td><a href="https://github.com/mom-ocean/MOM6/search?q=USE_THICKNESS_DIFFUSE_ANN" target="_blank" rel="noopener">USE_THICKNESS_DIFFUSE_ANN</a></td><td class="units">Boolean</td><td class="val a unset" data-label="A: reference">(not in this version)</td><td class="val b" data-label="B: this run" markdown="span">False [line 1154](parameters/isomip-plus-ocean0.md#L1154){.ln}</td></tr><tr class="mod"><td colspan="4">MOM_tracer_flow_control</td></tr><tr class="param" markdown="1"><td><a href="https://github.com/mom-ocean/MOM6/search?q=USE_FILE_DYES" target="_blank" rel="noopener">USE_FILE_DYES</a></td><td class="units">Boolean</td><td class="val a unset" data-label="A: reference">(not in this version)</td><td class="val b" data-label="B: this run" markdown="span">False [line 473](parameters/isomip-plus-ocean0.md#L473){.ln}</td></tr><tr class="mod"><td colspan="4">MOM_vert_friction</td></tr><tr class="param" markdown="1"><td><a href="https://github.com/mom-ocean/MOM6/search?q=CFL_REPORT_FOLLOW" target="_blank" rel="noopener">CFL_REPORT_FOLLOW</a></td><td class="units">Boolean</td><td class="val a unset" data-label="A: reference">(not in this version)</td><td class="val b" data-label="B: this run" markdown="span">False [line 1550](parameters/isomip-plus-ocean0.md#L1550){.ln}</td></tr><tr class="mod"><td colspan="4">ocean_stochastics_init</td></tr><tr class="param" markdown="1"><td><a href="https://github.com/mom-ocean/MOM6/search?q=STOCHASTICS_ANSWER_DATE" target="_blank" rel="noopener">STOCHASTICS_ANSWER_DATE</a></td><td class="units"></td><td class="val a unset" data-label="A: reference">(not in this version)</td><td class="val b" data-label="B: this run" markdown="span">20250101 [line 2285](parameters/isomip-plus-ocean0.md#L2285){.ln}</td></tr></tbody></table>

### Provenance

| What | Value |
|---|---|
| Configuration | [access-idealised-configs branch `isomip-plus-ocean0-sigmashelfzstar`](https://github.com/ACCESS-Community-Hub/access-idealised-configs/tree/isomip-plus-ocean0-sigmashelfzstar) `094d9177` |
| Input file | [claireyung/isomip-test-mom6-for-iom3-configs](https://github.com/claireyung/isomip-test-mom6-for-iom3-configs) `3b86dc0b` |
| ACCESS-OM3 module | `access-om3/2026.11.000` |
| MOM6 source code | `ACCESS-NRI/MOM6 2026.11.000 67ac459a870372751cf0b15bbd1b49614139d43a` |
| Executable | `/g/data/vk83/apps/spack/1.1/release/linux-x86_64_v4/access-mom6-2026.11.000-waepi33evn6gsl57uvfuqfysytvoy43c/bin/mom6-solo` |
| Executable md5 | `18eeec8ff65db2737c592497e705f0f1` |
| payu | `1.3.6_1` (module `payu/1.3.6_1`) |
| Date tested | 2026-12-02 |
| PBS Job Id | `185718794.gadi-pbs` |
| PBS Exit Status | `0` |
| PBS Service Units | `9.01` |
| PBS NCPUs Requested | `48` |
| PBS Walltime Used | `00:05:38` |
| PBS Memory Used | `10.93GB` |

??? info "Input files and md5 hashes (from payu `manifests/input.yaml`)"
    | File | md5 | Comes from |
    |---|---|---|
    | `INPUT/Ocean0_3D_Claire.nc` | `a9e43676e2c0acbfe1d48ce856d2ff84` | `isomip-plus/input-repo/INPUT/Ocean0_3D_Claire.nc` |

??? info "Run-time environment (selected variables from payu's `env.yaml`)"
    | Variable | Value |
    |---|---|
    | `LD_LIBRARY_PATH` | `/apps/openmpi/4.1.7/lib:/apps/openmpi/4.1.7/lib/profilers` |
    | `LOADEDMODULES` | `openmpi/4.1.7:access3-share/2026.03.004-4lwyvn5:access-cice/CICE6.6.3-2026.11.0-vyg4k3r:access-mocsy/2025.07.002-a4hpk6v:access-generic-tracers/2026.10.000-isy5g3g:access-mom6/2026.11.000-waepi33:access-ww3/2026.03.002-hmsubz2:access3/2026.03.004-jv62ykk:access-om3/2026.11.000:pbs` |
    | `OMPI_MCA_orte_tmpdir_base` | `/jobfs/185718794.gadi-pbs` |
    | `PAYU_TELEMETRY_ENV_VERSION` | `1.3.6_1` |
    | `PBS_NCI_NCPUS_PER_NODE` | `104` |
    | `PBS_NCPUS` | `48` |
    | `PBS_QUEUE` | `normalsr-exec` |

??? info "payu config.yaml written by the script"
    ```yaml
    # payu configuration for ISOMIP+ Ocean0 (written by isomip-plus-ocean0.sh)
    project: tm70
    queue: normalsr          # mom6-solo is compiled for Sapphire Rapids nodes
    ncpus: 48
    walltime: 01:00:00
    jobname: isomip-plus
    experiment: isomip-plus-ocean0
    laboratory: /g/data/tm70/cyb561/repos/claude/mom6-idealised-configs/runs/lab

    model: mom6
    exe: mom6-solo
    input:
      - /g/data/tm70/cyb561/repos/claude/mom6-idealised-configs/runs/isomip-plus/input-repo/INPUT
    modules:
      use:
        - /g/data/vk83/modules
      load:
        - access-om3/2026.11.000

    collate: false
    runlog: false            # don't commit run logs into the cloned repository
    metadata:
      enable: false
    ```

??? info "Output files"
    | File | Size | What it is |
    |---|---|---|
    | `ISOMIP_IC.nc` | 39.91 MB |  |
    | `Vertical_coordinate.nc` | 0.00 MB | The vertical coordinate: target values of the layers or levels |
    | `ave_prog.nc` | 175.63 MB | Diagnostics set in `diag_table`: time averages of `u`, `v`, `h`, `e`, `temp`, `salt`, every 5 days |
    | `forcing.nc` | 27.77 MB | Diagnostics set in `diag_table`: snapshots of `taux`, `tauy`, `ustar`, `PRCmE`, `LwLatSens`, `p_surf`, `salt_flux`, `sensible`, every 1 days |
    | `ice.nc` | 51.97 MB | Diagnostics set in `diag_table`: snapshots of `area_shelf_h`, `shelf_mass`, `h_shelf`, `mass_flux`, `melt_rate`, `thermal_driving`, `haline_driving`, `sbdry` and 7 more, every 1 days |
    | `ocean.stats.nc` | 0.93 MB | Domain totals at each energy-save time (energy, mass, heat, salt, maximum CFL); the netCDF form of `ocean.stats` |
    | `ocean_geometry.nc` | 1.82 MB | Static grid: coordinates, cell sizes and areas, bottom depth `D`, Coriolis parameter, land mask |

