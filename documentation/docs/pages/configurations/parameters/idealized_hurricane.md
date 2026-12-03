---
search:
  exclude: true
---

# idealized_hurricane: MOM_parameter_doc.all

Every MOM6 parameter of the tested run of [idealized_hurricane](../mom6examples/idealized_hurricane.md), as MOM6 wrote it to `MOM_parameter_doc.all` in the run's output folder. Line numbers match the file.

<pre class="paramdoc"><span id="L1">! This file was written by the model and records all non-layout or debugging parameters used at run-time.</span>
<span id="L2"></span>
<span id="L3">! === module MOM ===</span>
<span id="L4">SPLIT = True                    !   [Boolean] default = True</span>
<span id="L5">                                ! Use the split time stepping if true.</span>
<span id="L6">SPLIT_RK2B = False              !   [Boolean] default = False</span>
<span id="L7">                                ! If true, use a version of the split explicit time stepping scheme that</span>
<span id="L8">                                ! exchanges velocities with step_MOM that have the average barotropic phase over</span>
<span id="L9">                                ! a baroclinic timestep rather than the instantaneous barotropic phase.</span>
<span id="L10">CALC_RHO_FOR_SEA_LEVEL = False  !   [Boolean] default = False</span>
<span id="L11">                                ! If true, the in-situ density is used to calculate the effective sea level that</span>
<span id="L12">                                ! is returned to the coupler. If false, the Boussinesq parameter RHO_0 is used.</span>
<span id="L13">ENABLE_THERMODYNAMICS = True    !   [Boolean] default = True</span>
<span id="L14">                                ! If true, Temperature and salinity are used as state variables.</span>
<span id="L15">USE_EOS = True                  !   [Boolean] default = True</span>
<span id="L16">                                ! If true,  density is calculated from temperature and salinity with an equation</span>
<span id="L17">                                ! of state.  If USE_EOS is true, ENABLE_THERMODYNAMICS must be true as well.</span>
<span id="L18">DIABATIC_FIRST = False          !   [Boolean] default = False</span>
<span id="L19">                                ! If true, apply diabatic and thermodynamic processes, including buoyancy</span>
<span id="L20">                                ! forcing and mass gain or loss, before stepping the dynamics forward.</span>
<span id="L21">USE_CONTEMP_ABSSAL = False      !   [Boolean] default = False</span>
<span id="L22">                                ! If true, the prognostics T&amp;S are the conservative temperature and absolute</span>
<span id="L23">                                ! salinity. Care should be taken to convert them to potential temperature and</span>
<span id="L24">                                ! practical salinity before exchanging them with the coupler and/or reporting</span>
<span id="L25">                                ! T&amp;S diagnostics.</span>
<span id="L26">ADIABATIC = False               !   [Boolean] default = False</span>
<span id="L27">                                ! There are no diapycnal mass fluxes if ADIABATIC is true.  This assumes that KD</span>
<span id="L28">                                ! = 0.0 and that there is no buoyancy forcing, but makes the model faster by</span>
<span id="L29">                                ! eliminating subroutine calls.</span>
<span id="L30">DO_DYNAMICS = True              !   [Boolean] default = True</span>
<span id="L31">                                ! If False, skips the dynamics calls that update u &amp; v, as well as the gravity</span>
<span id="L32">                                ! wave adjustment to h. This may be a fragile feature, but can be useful during</span>
<span id="L33">                                ! development</span>
<span id="L34">OFFLINE_TRACER_MODE = False     !   [Boolean] default = False</span>
<span id="L35">                                ! If true, barotropic and baroclinic dynamics, thermodynamics are all bypassed</span>
<span id="L36">                                ! with all the fields necessary to integrate the tracer advection and diffusion</span>
<span id="L37">                                ! equation are read in from files stored from a previous integration of the</span>
<span id="L38">                                ! prognostic model. NOTE: This option only used in the ocean_solo_driver.</span>
<span id="L39">USE_REGRIDDING = True           !   [Boolean] default = False</span>
<span id="L40">                                ! If True, use the ALE algorithm (regridding/remapping). If False, use the</span>
<span id="L41">                                ! layered isopycnal algorithm.</span>
<span id="L42">REMAP_UV_USING_OLD_ALG = False  !   [Boolean] default = False</span>
<span id="L43">                                ! If true, uses the old remapping-via-a-delta-z method for remapping u and v. If</span>
<span id="L44">                                ! false, uses the new method that remaps between grids described by an old and</span>
<span id="L45">                                ! new thickness.</span>
<span id="L46">REMAP_AUXILIARY_VARS = False    !   [Boolean] default = False</span>
<span id="L47">                                ! If true, apply ALE remapping to all of the auxiliary 3-dimensional variables</span>
<span id="L48">                                ! that are needed to reproduce across restarts, similarly to what is already</span>
<span id="L49">                                ! being done with the primary state variables.  The default should be changed to</span>
<span id="L50">                                ! true.</span>
<span id="L51">BULKMIXEDLAYER = False          !   [Boolean] default = False</span>
<span id="L52">                                ! If true, use a Kraus-Turner-like bulk mixed layer with transitional buffer</span>
<span id="L53">                                ! layers.  Layers 1 through NKML+NKBL have variable densities. There must be at</span>
<span id="L54">                                ! least NKML+NKBL+1 layers if BULKMIXEDLAYER is true. BULKMIXEDLAYER can not be</span>
<span id="L55">                                ! used with USE_REGRIDDING. The default is influenced by ENABLE_THERMODYNAMICS.</span>
<span id="L56">USE_POROUS_BARRIER = False      !   [Boolean] default = False</span>
<span id="L57">                                ! If true, use porous barrier to constrain the widths and face areas at the</span>
<span id="L58">                                ! edges of the grid cells.</span>
<span id="L59">BATHYMETRY_AT_VEL = False       !   [Boolean] default = False</span>
<span id="L60">                                ! If true, there are separate values for the basin depths at velocity points.</span>
<span id="L61">                                ! Otherwise the effects of topography are entirely determined from thickness</span>
<span id="L62">                                ! points.</span>
<span id="L63">ENABLE_BUGS_BY_DEFAULT = True   !   [Boolean] default = True</span>
<span id="L64">                                ! If true, the defaults for certain recently added bug-fix flags are set to</span>
<span id="L65">                                ! recreate the bugs so that the code can be moved forward without changing</span>
<span id="L66">                                ! answers for existing configurations.  The defaults for groups of bug-fix flags</span>
<span id="L67">                                ! are periodically changed to correct the bugs, at which point this parameter</span>
<span id="L68">                                ! will no longer be used to set their default.  Setting this to false means that</span>
<span id="L69">                                ! bugs are only used if they are actively selected, but it also means that</span>
<span id="L70">                                ! answers may change when code is updated due to newly found bugs.</span>
<span id="L71">DT = 300.0                      !   [s]</span>
<span id="L72">                                ! The (baroclinic) dynamics time step.  The time-step that is actually used will</span>
<span id="L73">                                ! be an integer fraction of the forcing time-step (DT_FORCING in ocean-only mode</span>
<span id="L74">                                ! or the coupling timestep in coupled mode.)</span>
<span id="L75">DT_THERM = 300.0                !   [s] default = 300.0</span>
<span id="L76">                                ! The thermodynamic time step. Ideally DT_THERM should be an integer multiple of</span>
<span id="L77">                                ! DT and of DT_TRACER_ADVECT and less than the forcing or coupling time-step.</span>
<span id="L78">                                ! However, if THERMO_SPANS_COUPLING is true, DT_THERM can be an integer multiple</span>
<span id="L79">                                ! of the coupling timestep. By default DT_THERM is set to DT.</span>
<span id="L80">THERMO_SPANS_COUPLING = False   !   [Boolean] default = False</span>
<span id="L81">                                ! If true, the MOM will take thermodynamic timesteps that can be longer than the</span>
<span id="L82">                                ! coupling timestep. The actual thermodynamic timestep that is used in this case</span>
<span id="L83">                                ! is the largest integer multiple of the coupling timestep that is less than or</span>
<span id="L84">                                ! equal to DT_THERM.</span>
<span id="L85">DT_TRACER_ADVECT = 300.0        !   [s] default = 300.0</span>
<span id="L86">                                ! The tracer advection time step. Ideally DT_TRACER_ADVECT should be an integer</span>
<span id="L87">                                ! multiple of DT, less than DT_THERM, and less than the forcing or coupling</span>
<span id="L88">                                ! time-step. However, if TRADV_SPANS_COUPLING is true, DT_TRACER_ADVECT can be</span>
<span id="L89">                                ! longer than the coupling timestep. By default DT_TRACER_ADVECT is set to</span>
<span id="L90">                                ! DT_THERM.</span>
<span id="L91">TRADV_SPANS_COUPLING = False    !   [Boolean] default = False</span>
<span id="L92">                                ! If true, the MOM will take tracer advection timesteps that can be longer than</span>
<span id="L93">                                ! the coupling timestep. The actual tracer advection timestep that is used in</span>
<span id="L94">                                ! this case is the largest integer multiple of the coupling timestep that is</span>
<span id="L95">                                ! less than or equal to DT_TRACER_ADVECT.</span>
<span id="L96">THICKNESSDIFFUSE = False        !   [Boolean] default = False</span>
<span id="L97">                                ! If true, isopycnal surfaces are diffused with a Laplacian coefficient of KHTH.</span>
<span id="L98">APPLY_INTERFACE_FILTER = False  !   [Boolean] default = False</span>
<span id="L99">                                ! If true, model interface heights are subjected to a grid-scale dependent</span>
<span id="L100">                                ! spatial smoothing, often with biharmonic filter.</span>
<span id="L101">HMIX_SFC_PROP = 1.0             !   [m] default = 1.0</span>
<span id="L102">                                ! If BULKMIXEDLAYER is false, HMIX_SFC_PROP is the depth over which to average</span>
<span id="L103">                                ! to find surface properties like SST and SSS or density (but not surface</span>
<span id="L104">                                ! velocities).</span>
<span id="L105">HMIX_UV_SFC_PROP = 0.0          !   [m] default = 0.0</span>
<span id="L106">                                ! If BULKMIXEDLAYER is false, HMIX_UV_SFC_PROP is the depth over which to</span>
<span id="L107">                                ! average to find surface flow properties, SSU, SSV. A non-positive value</span>
<span id="L108">                                ! indicates no averaging.</span>
<span id="L109">HFREEZE = -1.0                  !   [m] default = -1.0</span>
<span id="L110">                                ! If HFREEZE &gt; 0, melt potential will be computed. The actual depth over which</span>
<span id="L111">                                ! melt potential is computed will be min(HFREEZE, OBLD), where OBLD is the</span>
<span id="L112">                                ! boundary layer depth. If HFREEZE &lt;= 0 (default), melt potential will not be</span>
<span id="L113">                                ! computed.</span>
<span id="L114">INTERPOLATE_P_SURF = False      !   [Boolean] default = False</span>
<span id="L115">                                ! If true, linearly interpolate the surface pressure over the coupling time</span>
<span id="L116">                                ! step, using the specified value at the end of the step.</span>
<span id="L117">DTBT_RESET_PERIOD = -1.0        !   [s] default = -1.0</span>
<span id="L118">                                ! The period between recalculations of DTBT (if DTBT &lt;= 0). If DTBT_RESET_PERIOD</span>
<span id="L119">                                ! is negative, DTBT is set based only on information available at</span>
<span id="L120">                                ! initialization.  If 0, DTBT will be set every dynamics time step. Values</span>
<span id="L121">                                ! between 0 and DT are treated as 0.  The default is set by DT_THERM. This is</span>
<span id="L122">                                ! only used if SPLIT is true.</span>
<span id="L123">FRAZIL = False                  !   [Boolean] default = False</span>
<span id="L124">                                ! If true, water freezes if it gets too cold, and the accumulated heat deficit</span>
<span id="L125">                                ! is returned in the surface state.  FRAZIL is only used if</span>
<span id="L126">                                ! ENABLE_THERMODYNAMICS is true.</span>
<span id="L127">DO_GEOTHERMAL = False           !   [Boolean] default = False</span>
<span id="L128">                                ! If true, apply geothermal heating.</span>
<span id="L129">BOUND_SALINITY = False          !   [Boolean] default = False</span>
<span id="L130">                                ! If true, limit salinity to being positive. (The sea-ice model may ask for more</span>
<span id="L131">                                ! salt than is available and drive the salinity negative otherwise.)</span>
<span id="L132">SALINITY_UNDERFLOW = 0.0        !   [PPT] default = 0.0</span>
<span id="L133">                                ! A tiny value of salinity below which the it is set to 0.  For reference, one</span>
<span id="L134">                                ! molecule of salt per square meter of ocean is of order 1e-29 ppt.</span>
<span id="L135">TEMPERATURE_UNDERFLOW = 0.0     !   [degC] default = 0.0</span>
<span id="L136">                                ! A tiny magnitude of temperatures below which they are set to 0.</span>
<span id="L137">C_P = 3991.86795711963          !   [J kg-1 K-1] default = 3991.86795711963</span>
<span id="L138">                                ! The heat capacity of sea water, approximated as a constant. This is only used</span>
<span id="L139">                                ! if ENABLE_THERMODYNAMICS is true. The default value is from the TEOS-10</span>
<span id="L140">                                ! definition of conservative temperature.</span>
<span id="L141">USE_PSURF_IN_EOS = True         !   [Boolean] default = True</span>
<span id="L142">                                ! If true, always include the surface pressure contributions in equation of</span>
<span id="L143">                                ! state calculations.</span>
<span id="L144">P_REF = 2.0E+07                 !   [Pa] default = 2.0E+07</span>
<span id="L145">                                ! The pressure that is used for calculating the coordinate density.  (1 Pa = 1e4</span>
<span id="L146">                                ! dbar, so 2e7 is commonly used.) This is only used if USE_EOS and</span>
<span id="L147">                                ! ENABLE_THERMODYNAMICS are true.</span>
<span id="L148">NONBLOCKING_P_SURF_BUG = True   !   [Boolean] default = True</span>
<span id="L149">                                ! If true, recover a bug in which the non-blocking halo update of the surface</span>
<span id="L150">                                ! pressure is not completed before the halo points of forces%p_surf are copied</span>
<span id="L151">                                ! into tv%p_surf, so that those halo points hold the surface pressure from the</span>
<span id="L152">                                ! previous coupling step, or zeros on the first step after a restart.  This is</span>
<span id="L153">                                ! only used if NONBLOCKING_UPDATES and USE_PSURF_IN_EOS are true</span>
<span id="L154">FIRST_DIRECTION = 0             ! default = 0</span>
<span id="L155">                                ! An integer that indicates which direction goes first in parts of the code that</span>
<span id="L156">                                ! use directionally split updates, with even numbers (or 0) used for x- first</span>
<span id="L157">                                ! and odd numbers used for y-first.</span>
<span id="L158">ALTERNATE_FIRST_DIRECTION = False !   [Boolean] default = False</span>
<span id="L159">                                ! If true, after every dynamic timestep alternate whether the x- or y- direction</span>
<span id="L160">                                ! updates occur first in directionally split parts of the calculation. If this</span>
<span id="L161">                                ! is true, FIRST_DIRECTION applies at the start of a new run or if the next</span>
<span id="L162">                                ! first direction can not be found in the restart file.</span>
<span id="L163">CHECK_BAD_SURFACE_VALS = False  !   [Boolean] default = False</span>
<span id="L164">                                ! If true, check the surface state for ridiculous values.</span>
<span id="L165">DEFAULT_ANSWER_DATE = 99991231  ! default = 99991231</span>
<span id="L166">                                ! This sets the default value for the various _ANSWER_DATE parameters.</span>
<span id="L167">SURFACE_ANSWER_DATE = 99991231  ! default = 99991231</span>
<span id="L168">                                ! The vintage of the expressions for the surface properties.  Values below</span>
<span id="L169">                                ! 20190101 recover the answers from the end of 2018, while higher values use</span>
<span id="L170">                                ! updated and more robust forms of the same expressions.</span>
<span id="L171">SAVE_INITIAL_CONDS = False      !   [Boolean] default = False</span>
<span id="L172">                                ! If true, write the initial conditions to a file given by IC_OUTPUT_FILE.</span>
<span id="L173">IC_OUTPUT_FILE = &quot;MOM_IC&quot;       ! default = &quot;MOM_IC&quot;</span>
<span id="L174">                                ! The file into which to write the initial conditions.</span>
<span id="L175">WRITE_GEOM = 1                  ! default = 1</span>
<span id="L176">                                ! If =0, never write the geometry and vertical grid files. If =1, write the</span>
<span id="L177">                                ! geometry and vertical grid files only for a new simulation. If =2, always</span>
<span id="L178">                                ! write the geometry and vertical grid files. Other values are invalid.</span>
<span id="L179">GEOM_FILE = &quot;ocean_geometry&quot;    ! default = &quot;ocean_geometry&quot;</span>
<span id="L180">                                ! The file into which to write the ocean geometry.</span>
<span id="L181">USE_DBCLIENT = False            !   [Boolean] default = False</span>
<span id="L182">                                ! If true, initialize a client to a remote database that can be used for online</span>
<span id="L183">                                ! analysis and machine-learning inference.</span>
<span id="L184">ICE_SHELF = False               !   [Boolean] default = False</span>
<span id="L185">                                ! If true, enables the ice shelf model.</span>
<span id="L186">USE_PARTICLES = False           !   [Boolean] default = False</span>
<span id="L187">                                ! If true, use the particles package.</span>
<span id="L188">ENSEMBLE_OCEAN = False          !   [Boolean] default = False</span>
<span id="L189">                                ! If False, The model is being run in serial mode as a single realization. If</span>
<span id="L190">                                ! True, The current model realization is part of a larger ensemble and at the</span>
<span id="L191">                                ! end of step MOM, we will perform a gather of the ensemble members for</span>
<span id="L192">                                ! statistical evaluation and/or data assimilation.</span>
<span id="L193">HOMOGENIZE_FORCINGS = False     !   [Boolean] default = False</span>
<span id="L194">                                ! If True, homogenize the forces and fluxes.</span>
<span id="L195"></span>
<span id="L196">! === module MOM_domains ===</span>
<span id="L197">REENTRANT_X = False             !   [Boolean] default = True</span>
<span id="L198">                                ! If true, the domain is zonally reentrant.</span>
<span id="L199">REENTRANT_Y = False             !   [Boolean] default = False</span>
<span id="L200">                                ! If true, the domain is meridionally reentrant.</span>
<span id="L201">TRIPOLAR_N = False              !   [Boolean] default = False</span>
<span id="L202">                                ! Use tripolar connectivity at the northern edge of the domain.  With</span>
<span id="L203">                                ! TRIPOLAR_N, NIGLOBAL must be even.</span>
<span id="L204">NIGLOBAL = 300                  !</span>
<span id="L205">                                ! The total number of thickness grid points in the x-direction in the physical</span>
<span id="L206">                                ! domain. With STATIC_MEMORY_ this is set in MOM_memory.h at compile time.</span>
<span id="L207">NJGLOBAL = 180                  !</span>
<span id="L208">                                ! The total number of thickness grid points in the y-direction in the physical</span>
<span id="L209">                                ! domain. With STATIC_MEMORY_ this is set in MOM_memory.h at compile time.</span>
<span id="L210">NIHALO = 4                      ! default = 4</span>
<span id="L211">                                ! The number of halo points on each side in the x-direction.  How this is set</span>
<span id="L212">                                ! varies with the calling component and static or dynamic memory configuration.</span>
<span id="L213">NJHALO = 4                      ! default = 4</span>
<span id="L214">                                ! The number of halo points on each side in the y-direction.  How this is set</span>
<span id="L215">                                ! varies with the calling component and static or dynamic memory configuration.</span>
<span id="L216"></span>
<span id="L217">! === module MOM_hor_index ===</span>
<span id="L218">! Sets the horizontal array index types.</span>
<span id="L219"></span>
<span id="L220">! === module MOM_grid ===</span>
<span id="L221">! Parameters providing information about the lateral grid.</span>
<span id="L222">REFERENCE_HEIGHT = 0.0          !   [m] default = 0.0</span>
<span id="L223">                                ! A reference value for geometric height fields, such as bathyT.</span>
<span id="L224"></span>
<span id="L225">! === module MOM_grid_init ===</span>
<span id="L226">GRID_CONFIG = &quot;cartesian&quot;       !</span>
<span id="L227">                                ! A character string that determines the method for defining the horizontal</span>
<span id="L228">                                ! grid.  Current options are:</span>
<span id="L229">                                !     mosaic - read the grid from a mosaic (supergrid)</span>
<span id="L230">                                !              file set by GRID_FILE.</span>
<span id="L231">                                !     cartesian - use a (flat) Cartesian grid.</span>
<span id="L232">                                !     spherical - use a simple spherical grid.</span>
<span id="L233">                                !     mercator - use a Mercator spherical grid.</span>
<span id="L234">AXIS_UNITS = &quot;km&quot;               ! default = &quot;degrees&quot;</span>
<span id="L235">                                ! The units for the Cartesian axes. Valid entries are:</span>
<span id="L236">                                !     degrees - degrees of latitude and longitude</span>
<span id="L237">                                !     m or meter(s) - meters</span>
<span id="L238">                                !     k or km or kilometer(s) - kilometers</span>
<span id="L239">SOUTHLAT = 0.0                  !   [km]</span>
<span id="L240">                                ! The southern latitude of the domain or the equivalent starting value for the</span>
<span id="L241">                                ! y-axis.</span>
<span id="L242">LENLAT = 1800.0                 !   [km]</span>
<span id="L243">                                ! The latitudinal or y-direction length of the domain.</span>
<span id="L244">WESTLON = 0.0                   !   [km] default = 0.0</span>
<span id="L245">                                ! The western longitude of the domain or the equivalent starting value for the</span>
<span id="L246">                                ! x-axis.</span>
<span id="L247">LENLON = 3000.0                 !   [km]</span>
<span id="L248">                                ! The longitudinal or x-direction length of the domain.</span>
<span id="L249">RAD_EARTH = 6.378E+06           !   [m] default = 6.378E+06</span>
<span id="L250">                                ! The radius of the Earth.</span>
<span id="L251">READ_MEAN_SEA_LEVEL = False     !   [Boolean] default = False</span>
<span id="L252">                                ! If true, use a 2D map for time mean sea level, which is used to calculate time</span>
<span id="L253">                                ! mean ocean total thickness.</span>
<span id="L254">TOPO_CONFIG = &quot;flat&quot;            !</span>
<span id="L255">                                ! This specifies how bathymetry is specified:</span>
<span id="L256">                                !     file - read bathymetric information from the file</span>
<span id="L257">                                !       specified by (TOPO_FILE).</span>
<span id="L258">                                !     flat - flat bottom set to MAXIMUM_DEPTH.</span>
<span id="L259">                                !     bowl - an analytically specified bowl-shaped basin</span>
<span id="L260">                                !       ranging between MAXIMUM_DEPTH and MINIMUM_DEPTH.</span>
<span id="L261">                                !     spoon - a similar shape to &#x27;bowl&#x27;, but with an vertical</span>
<span id="L262">                                !       wall at the southern face.</span>
<span id="L263">                                !     halfpipe - a zonally uniform channel with a half-sine</span>
<span id="L264">                                !       profile in the meridional direction.</span>
<span id="L265">                                !     bbuilder - build topography from list of functions.</span>
<span id="L266">                                !     benchmark - use the benchmark test case topography.</span>
<span id="L267">                                !     Neverworld - use the Neverworld test case topography.</span>
<span id="L268">                                !     DOME - use a slope and channel configuration for the</span>
<span id="L269">                                !       DOME sill-overflow test case.</span>
<span id="L270">                                !     ISOMIP - use a slope and channel configuration for the</span>
<span id="L271">                                !       ISOMIP test case.</span>
<span id="L272">                                !     DOME2D - use a shelf and slope configuration for the</span>
<span id="L273">                                !       DOME2D gravity current/overflow test case.</span>
<span id="L274">                                !     Kelvin - flat but with rotated land mask.</span>
<span id="L275">                                !     seamount - Gaussian bump for spontaneous motion test case.</span>
<span id="L276">                                !     dumbbell - Sloshing channel with reservoirs on both ends.</span>
<span id="L277">                                !     shelfwave - exponential slope for shelfwave test case.</span>
<span id="L278">                                !     Phillips - ACC-like idealized topography used in the Phillips config.</span>
<span id="L279">                                !     dense - Denmark Strait-like dense water formation and overflow.</span>
<span id="L280">                                !     USER - call a user modified routine.</span>
<span id="L281">MINIMUM_DEPTH = 0.0             !   [m] default = 0.0</span>
<span id="L282">                                ! The minimum depth of the ocean.</span>
<span id="L283">MAXIMUM_DEPTH = 4000.0          !   [m]</span>
<span id="L284">                                ! The maximum depth of the ocean.</span>
<span id="L285"></span>
<span id="L286">! === module MOM_open_boundary ===</span>
<span id="L287">! Controls where open boundaries are located, what kind of boundary condition to impose, and what data to apply,</span>
<span id="L288">! if any.</span>
<span id="L289">OBC_NUMBER_OF_SEGMENTS = 0      ! default = 0</span>
<span id="L290">                                ! The number of open boundary segments.</span>
<span id="L291">MASKING_DEPTH = -9999.0         !   [m] default = -9999.0</span>
<span id="L292">                                ! The depth below which to mask points as land points, for which all fluxes are</span>
<span id="L293">                                ! zeroed out. MASKING_DEPTH is ignored if it has the special default value.</span>
<span id="L294"></span>
<span id="L295">! === module MOM_fixed_initialization ===</span>
<span id="L296">CHANNEL_CONFIG = &quot;none&quot;         ! default = &quot;none&quot;</span>
<span id="L297">                                ! A parameter that determines which set of channels are</span>
<span id="L298">                                ! restricted to specific  widths.  Options are:</span>
<span id="L299">                                !     none - All channels have the grid width.</span>
<span id="L300">                                !     global_1deg - Sets 16 specific channels appropriate</span>
<span id="L301">                                !       for a 1-degree model, as used in CM2G.</span>
<span id="L302">                                !     list - Read the channel locations and widths from a</span>
<span id="L303">                                !       text file, like MOM_channel_list in the MOM_SIS</span>
<span id="L304">                                !       test case.</span>
<span id="L305">                                !     file - Read open face widths everywhere from a</span>
<span id="L306">                                !       NetCDF file on the model grid.</span>
<span id="L307">SUBGRID_TOPO_AT_VEL = False     !   [Boolean] default = False</span>
<span id="L308">                                ! If true, use variables from TOPO_AT_VEL_FILE as parameters for porous barrier.</span>
<span id="L309">ROTATION = &quot;betaplane&quot;          ! default = &quot;2omegasinlat&quot;</span>
<span id="L310">                                ! This specifies how the Coriolis parameter is specified:</span>
<span id="L311">                                !     2omegasinlat - Use twice the planetary rotation rate</span>
<span id="L312">                                !       times the sine of latitude.</span>
<span id="L313">                                !     betaplane - Use a beta-plane or f-plane.</span>
<span id="L314">                                !     USER - call a user modified routine.</span>
<span id="L315">F_0 = 6.8103E-05                !   [s-1] default = 0.0</span>
<span id="L316">                                ! The reference value of the Coriolis parameter with the betaplane option.</span>
<span id="L317">BETA = 0.0                      !   [m-1 s-1] default = 0.0</span>
<span id="L318">                                ! The northward gradient of the Coriolis parameter with the betaplane option.</span>
<span id="L319">BETA_LAT_REF = 0.0              !   [kilometers] default = 0.0</span>
<span id="L320">                                ! The reference latitude (origin) of the beta-plane</span>
<span id="L321">GRID_ROTATION_ANGLE_BUGS = False !   [Boolean] default = False</span>
<span id="L322">                                ! If true, use an older algorithm to calculate the sine and cosines needed</span>
<span id="L323">                                ! rotate between grid-oriented directions and true north and east.  Differences</span>
<span id="L324">                                ! arise at the tripolar fold.</span>
<span id="L325"></span>
<span id="L326">! === module MOM_verticalGrid ===</span>
<span id="L327">! Parameters providing information about the vertical grid.</span>
<span id="L328">G_EARTH = 9.8                   !   [m s-2] default = 9.8</span>
<span id="L329">                                ! The gravitational acceleration of the Earth.</span>
<span id="L330">RHO_0 = 1035.0                  !   [kg m-3] default = 1035.0</span>
<span id="L331">                                ! The mean ocean density used with BOUSSINESQ true to calculate accelerations</span>
<span id="L332">                                ! and the mass for conservation properties, or with BOUSSINESQ false to convert</span>
<span id="L333">                                ! some parameters from vertical units of m to kg m-2.</span>
<span id="L334">BOUSSINESQ = True               !   [Boolean] default = True</span>
<span id="L335">                                ! If true, make the Boussinesq approximation.</span>
<span id="L336">ANGSTROM = 1.0E-10              !   [m] default = 1.0E-10</span>
<span id="L337">                                ! The minimum layer thickness, usually one-Angstrom.</span>
<span id="L338">H_TO_M = 1.0                    !   [m H-1] default = 1.0</span>
<span id="L339">                                ! A constant that translates the model&#x27;s internal units of thickness into m.</span>
<span id="L340">NK = 80                         !   [nondim]</span>
<span id="L341">                                ! The number of model layers.</span>
<span id="L342"></span>
<span id="L343">! === module MOM_tracer_registry ===</span>
<span id="L344"></span>
<span id="L345">! === module MOM_EOS ===</span>
<span id="L346">EQN_OF_STATE = &quot;LINEAR&quot;         ! default = &quot;WRIGHT_FULL&quot;</span>
<span id="L347">                                ! EQN_OF_STATE determines which ocean equation of state should be used.</span>
<span id="L348">                                ! Currently, the valid choices are &quot;LINEAR&quot;, &quot;UNESCO&quot;, &quot;JACKETT_MCD&quot;, &quot;WRIGHT&quot;,</span>
<span id="L349">                                ! &quot;WRIGHT_REDUCED&quot;, &quot;WRIGHT_FULL&quot;, &quot;NEMO&quot;, &quot;ROQUET_RHO&quot;, &quot;ROQUET_SPV&quot; and</span>
<span id="L350">                                ! &quot;TEOS10&quot;.  This is only used if USE_EOS is true.</span>
<span id="L351">RHO_REF_LINEAR_EOS = 1000.0     !   [kg m-3] default = 1000.0</span>
<span id="L352">                                ! When EQN_OF_STATE=LINEAR, this is the density at T=T_REF_LINEAR_EOS,</span>
<span id="L353">                                ! S=S_REF_LINEAR_EOS and p=P_REF_LINEAR_EOS</span>
<span id="L354">T_REF_LINEAR_EOS = 0.0          !   [degC] default = 0.0</span>
<span id="L355">                                ! When EQN_OF_STATE=LINEAR, this is the reference temperature.</span>
<span id="L356">S_REF_LINEAR_EOS = 0.0          !   [psu] default = 0.0</span>
<span id="L357">                                ! When EQN_OF_STATE=LINEAR, this is the reference salinity.</span>
<span id="L358">P_REF_LINEAR_EOS = 0.0          !   [Pa] default = 0.0</span>
<span id="L359">                                ! When EQN_OF_STATE=LINEAR, this is the reference pressure.</span>
<span id="L360">DRHO_DT = -0.2                  !   [kg m-3 K-1] default = -0.2</span>
<span id="L361">                                ! When EQN_OF_STATE=LINEAR, this is the partial derivative of density with</span>
<span id="L362">                                ! temperature.</span>
<span id="L363">DRHO_DS = 0.8                   !   [kg m-3 ppt-1] default = 0.8</span>
<span id="L364">                                ! When EQN_OF_STATE=LINEAR, this is the partial derivative of density with</span>
<span id="L365">                                ! salinity.</span>
<span id="L366">DRHO_DP = 0.0                   !   [s2 m-2] default = 0.0</span>
<span id="L367">                                ! When EQN_OF_STATE=LINEAR, this is the partial derivative of density with</span>
<span id="L368">                                ! pressure (the inverse of sound speed squared).</span>
<span id="L369">RHO_T0_S0 = 1000.0              !   [kg m-3] default = 1000.0</span>
<span id="L370">                                ! When EQN_OF_STATE=LINEAR, this is the density at T=0, S=0 and p=0.  If</span>
<span id="L371">                                ! RHO_TO_SO is specified, RHO_REF_LINEAR_EOS, T_REF_LINEAR_EOS, S_REF_LINEAR_EOS</span>
<span id="L372">                                ! and P_REF_LINEAR_EOS are not used.</span>
<span id="L373">EOS_QUADRATURE = False          !   [Boolean] default = False</span>
<span id="L374">                                ! If true, always use the generic (quadrature) code code for the integrals of</span>
<span id="L375">                                ! density.</span>
<span id="L376">TFREEZE_FORM = &quot;LINEAR&quot;         ! default = &quot;LINEAR&quot;</span>
<span id="L377">                                ! TFREEZE_FORM determines which expression should be used for the freezing</span>
<span id="L378">                                ! point.  Currently, the valid choices are &quot;LINEAR&quot;, &quot;MILLERO_78&quot;, &quot;TEOS_POLY&quot;,</span>
<span id="L379">                                ! &quot;TEOS10&quot;</span>
<span id="L380">TFREEZE_S0_P0 = 0.0             !   [degC] default = 0.0</span>
<span id="L381">                                ! When TFREEZE_FORM=LINEAR, this is the freezing potential temperature at S=0,</span>
<span id="L382">                                ! P=0.</span>
<span id="L383">DTFREEZE_DS = -0.054            !   [degC ppt-1] default = -0.054</span>
<span id="L384">                                ! When TFREEZE_FORM=LINEAR, this is the derivative of the freezing potential</span>
<span id="L385">                                ! temperature with salinity.</span>
<span id="L386">DTFREEZE_DP = 0.0               !   [degC Pa-1] default = 0.0</span>
<span id="L387">                                ! When TFREEZE_FORM=LINEAR, this is the derivative of the freezing potential</span>
<span id="L388">                                ! temperature with pressure.</span>
<span id="L389">TFREEZE_S_IS_PRACS = True       !   [Boolean] default = True</span>
<span id="L390">                                ! When True, the model will check if the model internal salinity is practical</span>
<span id="L391">                                ! salinity.  If the model uses absolute salinity, a conversion will be applied.</span>
<span id="L392">TFREEZE_T_IS_POTT = True        !   [Boolean] default = True</span>
<span id="L393">                                ! When True, the model will check if the model internal temperature is potential</span>
<span id="L394">                                ! temperature.  If the model uses conservative temperature, a conversion will be</span>
<span id="L395">                                ! applied.</span>
<span id="L396"></span>
<span id="L397">! === module MOM_restart ===</span>
<span id="L398">PARALLEL_RESTARTFILES = False   !   [Boolean] default = False</span>
<span id="L399">                                ! If true, the IO layout is used to group processors that write to the same</span>
<span id="L400">                                ! restart file or each processor writes its own (numbered) restart file. If</span>
<span id="L401">                                ! false, a single restart file is generated combining output from all PEs.</span>
<span id="L402">RESTARTFILE = &quot;MOM.res&quot;         ! default = &quot;MOM.res&quot;</span>
<span id="L403">                                ! The name-root of the restart file.</span>
<span id="L404">MAX_FIELDS = 100                ! default = 100</span>
<span id="L405">                                ! The maximum number of restart fields that can be used.</span>
<span id="L406">RESTART_CHECKSUMS_REQUIRED = True !   [Boolean] default = True</span>
<span id="L407">                                ! If true, require the restart checksums to match and error out otherwise. Users</span>
<span id="L408">                                ! may want to avoid this comparison if for example the restarts are made from a</span>
<span id="L409">                                ! run with a different mask_table than the current run, in which case the</span>
<span id="L410">                                ! checksums will not match and cause crash.</span>
<span id="L411">ENSEMBLE_APPENDIX_PREFIX = &quot;&quot;   ! default = &quot;&quot;</span>
<span id="L412">                                ! If set to a non-empty string, this value specifies the substring after which</span>
<span id="L413">                                ! the ensemble appendix is inserted in restart, initial conditions, and ocean</span>
<span id="L414">                                ! geometry file names. If the specified substring is not found in any of those</span>
<span id="L415">                                ! output file names, the model terminates with an error.</span>
<span id="L416">RESTART_SYMMETRIC_CHECKSUMS = False !   [Boolean] default = False</span>
<span id="L417">                                ! If true, do the restart checksums on all the edge points for a non-reentrant</span>
<span id="L418">                                ! grid.  This requires that SYMMETRIC_MEMORY_ is defined at compile time.</span>
<span id="L419">RESTART_STAGGERED_CHECKSUMS_BUG = True !   [Boolean] default = True</span>
<span id="L420">                                ! If true, recover a bug in which the restart checksums of fields at velocity or</span>
<span id="L421">                                ! corner points are calculated over a range that is shifted one point to the</span>
<span id="L422">                                ! west or south with symmetric memory.  Setting this to false changes the</span>
<span id="L423">                                ! checksums written into the restart files, so restarts written with it true</span>
<span id="L424">                                ! will fail their checksum test unless RESTART_CHECKSUMS_REQUIRED is also false.</span>
<span id="L425">RESTART_UNSIGNED_ZEROS = False  !   [Boolean] default = False</span>
<span id="L426">                                ! If true, convert any negative zeros that would be written to the restart file</span>
<span id="L427">                                ! into ordinary unsigned zeros.  This does not change answers, but it can be</span>
<span id="L428">                                ! helpful in comparing restart files after grid rotation, for example.</span>
<span id="L429">USE_FILTER = False              !   [Boolean] default = False</span>
<span id="L430">                                ! If true, use streaming band-pass filters to detect the instantaneous tidal</span>
<span id="L431">                                ! signals in the simulation.</span>
<span id="L432"></span>
<span id="L433">! === module MOM_tracer_flow_control ===</span>
<span id="L434">USE_USER_TRACER_EXAMPLE = False !   [Boolean] default = False</span>
<span id="L435">                                ! If true, use the USER_tracer_example tracer package.</span>
<span id="L436">USE_DOME_TRACER = False         !   [Boolean] default = False</span>
<span id="L437">                                ! If true, use the DOME_tracer tracer package.</span>
<span id="L438">USE_ISOMIP_TRACER = False       !   [Boolean] default = False</span>
<span id="L439">                                ! If true, use the ISOMIP_tracer tracer package.</span>
<span id="L440">USE_RGC_TRACER = False          !   [Boolean] default = False</span>
<span id="L441">                                ! If true, use the RGC_tracer tracer package.</span>
<span id="L442">USE_IDEAL_AGE_TRACER = False    !   [Boolean] default = False</span>
<span id="L443">                                ! If true, use the ideal_age_example tracer package.</span>
<span id="L444">USE_MARBL_TRACERS = False       !   [Boolean] default = False</span>
<span id="L445">                                ! If true, use the MARBL tracer package.</span>
<span id="L446">USE_REGIONAL_DYES = False       !   [Boolean] default = False</span>
<span id="L447">                                ! If true, use the regional_dyes tracer package.</span>
<span id="L448">USE_FILE_DYES = False           !   [Boolean] default = False</span>
<span id="L449">                                ! If true, use the file dyes tracer package.</span>
<span id="L450">USE_OIL_TRACER = False          !   [Boolean] default = False</span>
<span id="L451">                                ! If true, use the oil_tracer tracer package.</span>
<span id="L452">USE_ADVECTION_TEST_TRACER = False !   [Boolean] default = False</span>
<span id="L453">                                ! If true, use the advection_test_tracer tracer package.</span>
<span id="L454">USE_OCMIP2_CFC = False          !   [Boolean] default = False</span>
<span id="L455">                                ! If true, use the MOM_OCMIP2_CFC tracer package.</span>
<span id="L456">USE_CFC_CAP = False             !   [Boolean] default = False</span>
<span id="L457">                                ! If true, use the MOM_CFC_cap tracer package.</span>
<span id="L458">USE_generic_tracer = False      !   [Boolean] default = False</span>
<span id="L459">                                ! If true, use the MOM_generic_tracer packages.</span>
<span id="L460">USE_PSEUDO_SALT_TRACER = False  !   [Boolean] default = False</span>
<span id="L461">                                ! If true, use the pseudo salt tracer, typically run as a diagnostic.</span>
<span id="L462">USE_BOUNDARY_IMPULSE_TRACER = False !   [Boolean] default = False</span>
<span id="L463">                                ! If true, use the boundary impulse tracer.</span>
<span id="L464">USE_DYED_OBC_TRACER = False     !   [Boolean] default = False</span>
<span id="L465">                                ! If true, use the dyed_obc_tracer tracer package.</span>
<span id="L466">USE_NW2_TRACERS = False         !   [Boolean] default = False</span>
<span id="L467">                                ! If true, use the NeverWorld2 tracers.</span>
<span id="L468"></span>
<span id="L469">! === module MOM_coord_initialization ===</span>
<span id="L470">COORD_CONFIG = &quot;none&quot;           ! default = &quot;none&quot;</span>
<span id="L471">                                ! This specifies how layers are to be defined:</span>
<span id="L472">                                !     ALE or none - used to avoid defining layers in ALE mode</span>
<span id="L473">                                !     file - read coordinate information from the file</span>
<span id="L474">                                !       specified by (COORD_FILE).</span>
<span id="L475">                                !     BFB - Custom coords for buoyancy-forced basin case</span>
<span id="L476">                                !       based on SST_S, T_BOT and DRHO_DT.</span>
<span id="L477">                                !     linear - linear based on interfaces not layers</span>
<span id="L478">                                !     layer_ref - linear based on layer densities</span>
<span id="L479">                                !     ts_ref - use reference temperature and salinity</span>
<span id="L480">                                !     ts_range - use range of temperature and salinity</span>
<span id="L481">                                !       (T_REF and S_REF) to determine surface density</span>
<span id="L482">                                !       and GINT calculate internal densities.</span>
<span id="L483">                                !     gprime - use reference density (RHO_0) for surface</span>
<span id="L484">                                !       density and GINT calculate internal densities.</span>
<span id="L485">                                !     ts_profile - use temperature and salinity profiles</span>
<span id="L486">                                !       (read from COORD_FILE) to set layer densities.</span>
<span id="L487">                                !     USER - call a user modified routine.</span>
<span id="L488">GFS = 9.8                       !   [m s-2] default = 9.8</span>
<span id="L489">                                ! The reduced gravity at the free surface.</span>
<span id="L490">LIGHTEST_DENSITY = 1035.0       !   [kg m-3] default = 1035.0</span>
<span id="L491">                                ! The reference potential density used for layer 1.</span>
<span id="L492">REGRIDDING_COORDINATE_MODE = &quot;Z*&quot; ! default = &quot;LAYER&quot;</span>
<span id="L493">                                ! Coordinate mode for vertical regridding. Choose among the following</span>
<span id="L494">                                ! possibilities:  LAYER - Isopycnal or stacked shallow water layers</span>
<span id="L495">                                !  ZSTAR, Z* - stretched geopotential z*</span>
<span id="L496">                                !  SIGMA_SHELF_ZSTAR - stretched geopotential z* ignoring shelf</span>
<span id="L497">                                !  SIGMA - terrain following coordinates</span>
<span id="L498">                                !  RHO   - continuous isopycnal</span>
<span id="L499">                                !  HYCOM1 - HyCOM-like hybrid coordinate</span>
<span id="L500">                                !  HYBGEN - Hybrid coordinate from the Hycom hybgen code</span>
<span id="L501">                                !  ADAPTIVE - optimize for smooth neutral density surfaces</span>
<span id="L502">REGRIDDING_COORDINATE_UNITS = &quot;m&quot; ! default = &quot;m&quot;</span>
<span id="L503">                                ! Units of the regridding coordinate.</span>
<span id="L504">ALE_COORDINATE_CONFIG = &quot;FILE:vgrid.nc,dz&quot; ! default = &quot;UNIFORM&quot;</span>
<span id="L505">                                ! Determines how to specify the coordinate resolution. Valid options are:</span>
<span id="L506">                                !  PARAM       - use the vector-parameter ALE_RESOLUTION</span>
<span id="L507">                                !  UNIFORM[:N] - uniformly distributed</span>
<span id="L508">                                !  FILE:string - read from a file. The string specifies</span>
<span id="L509">                                !                the filename and variable name, separated</span>
<span id="L510">                                !                by a comma or space, e.g. FILE:lev.nc,dz</span>
<span id="L511">                                !                or FILE:lev.nc,interfaces=zw</span>
<span id="L512">                                !  WOA09[:N]   - the WOA09 vertical grid (approximately)</span>
<span id="L513">                                !  WOA09INT[:N] - layers spanned by the WOA09 depths</span>
<span id="L514">                                !  WOA23INT[:N] - layers spanned by the WOA23 depths</span>
<span id="L515">                                !  FNC1:string - FNC1:dz_min,H_total,power,precision</span>
<span id="L516">                                !  HYBRID:string - read from a file. The string specifies</span>
<span id="L517">                                !                the filename and two variable names, separated</span>
<span id="L518">                                !                by a comma or space, for sigma-2 and dz.</span>
<span id="L519">                                !                e.g. HYBRID:vgrid.nc,sigma2,dz</span>
<span id="L520">                                !  HYBRID_3D:string - read from a file. The string specifies</span>
<span id="L521">                                !                the filename and two 3D variable names, separated</span>
<span id="L522">                                !                by a comma or space, for sigma-2 and dz. The</span>
<span id="L523">                                !                latter can be FNC1:string which is used everywhere.</span>
<span id="L524">                                !                e.g. HYBRID_3D:vgrid.nc,sigma2,dz</span>
<span id="L525">                                !  HYBRID_MAP:string - read from a file. The string specifies</span>
<span id="L526">                                !                the filename and three variable names, separated</span>
<span id="L527">                                !                by a comma or space, for map, sigma-2 and dz.</span>
<span id="L528">                                !                Map is a spatial index array with, maxval(map)=N,</span>
<span id="L529">                                !                and the others are 2D arrays containing N profiles.</span>
<span id="L530">                                !                Map typically contains integer values, but it can</span>
<span id="L531">                                !                contain real values, I+w, which imply using</span>
<span id="L532">                                !                the weighted sum of profiles I and I+1.</span>
<span id="L533">                                !                Dz can be FNC1:string which is used everywhere.</span>
<span id="L534">                                !                e.g. HYBRID_MAP:vgrid.nc,map,sigma2,dz</span>
<span id="L535">!ALE_RESOLUTION = 40*2.5, 20*5.0, 10*10.0, 2*100.0, 2*250.0, 6*500.0 !   [m]</span>
<span id="L536">                                ! The distribution of vertical resolution for the target</span>
<span id="L537">                                ! grid used for Eulerian-like coordinates. For example,</span>
<span id="L538">                                ! in z-coordinate mode, the parameter is a list of level</span>
<span id="L539">                                ! thicknesses (in m). In sigma-coordinate mode, the list</span>
<span id="L540">                                ! is of non-dimensional fractions of the water column.</span>
<span id="L541">MIN_THICKNESS = 0.001           !   [m] default = 0.001</span>
<span id="L542">                                ! When regridding, this is the minimum layer thickness allowed.</span>
<span id="L543">USE_ADJUST_INTERFACE_MOTION = True !   [Boolean] default = True</span>
<span id="L544">                                ! When regridding, after the primary grid generation, call a function that</span>
<span id="L545">                                ! ensures positive layer thicknesses. Historically, this was required.</span>
<span id="L546">REMAPPING_SCHEME = &quot;PLM&quot;        ! default = &quot;PLM&quot;</span>
<span id="L547">                                ! This sets the reconstruction scheme used for vertical remapping for all</span>
<span id="L548">                                ! variables. It can be one of the following schemes:</span>
<span id="L549">                                ! PCM         (1st-order accurate)</span>
<span id="L550">                                ! PLM         (2nd-order accurate)</span>
<span id="L551">                                ! PLM_HYBGEN  (2nd-order accurate)</span>
<span id="L552">                                ! PPM_H4      (3rd-order accurate)</span>
<span id="L553">                                ! PPM_IH4     (3rd-order accurate)</span>
<span id="L554">                                ! PPM_HYBGEN  (3rd-order accurate)</span>
<span id="L555">                                ! WENO_HYBGEN (3rd-order accurate)</span>
<span id="L556">                                ! PQM_IH4IH3  (4th-order accurate)</span>
<span id="L557">                                ! PQM_IH6IH5  (5th-order accurate)</span>
<span id="L558">VELOCITY_REMAPPING_SCHEME = &quot;PLM&quot; ! default = &quot;PLM&quot;</span>
<span id="L559">                                ! This sets the reconstruction scheme used for vertical remapping of velocities.</span>
<span id="L560">                                ! By default it is the same as REMAPPING_SCHEME. It can be one of the following</span>
<span id="L561">                                ! schemes:</span>
<span id="L562">                                ! PCM         (1st-order accurate)</span>
<span id="L563">                                ! PLM         (2nd-order accurate)</span>
<span id="L564">                                ! PLM_HYBGEN  (2nd-order accurate)</span>
<span id="L565">                                ! PPM_H4      (3rd-order accurate)</span>
<span id="L566">                                ! PPM_IH4     (3rd-order accurate)</span>
<span id="L567">                                ! PPM_HYBGEN  (3rd-order accurate)</span>
<span id="L568">                                ! WENO_HYBGEN (3rd-order accurate)</span>
<span id="L569">                                ! PQM_IH4IH3  (4th-order accurate)</span>
<span id="L570">                                ! PQM_IH6IH5  (5th-order accurate)</span>
<span id="L571">FATAL_CHECK_RECONSTRUCTIONS = False !   [Boolean] default = False</span>
<span id="L572">                                ! If true, cell-by-cell reconstructions are checked for consistency and if</span>
<span id="L573">                                ! non-monotonicity or an inconsistency is detected then a FATAL error is issued.</span>
<span id="L574">FATAL_CHECK_REMAPPING = False   !   [Boolean] default = False</span>
<span id="L575">                                ! If true, the results of remapping are checked for conservation and new extrema</span>
<span id="L576">                                ! and if an inconsistency is detected then a FATAL error is issued.</span>
<span id="L577">REMAP_BOUND_INTERMEDIATE_VALUES = False !   [Boolean] default = False</span>
<span id="L578">                                ! If true, the values on the intermediate grid used for remapping are forced to</span>
<span id="L579">                                ! be bounded, which might not be the case due to round off.</span>
<span id="L580">REMAP_BOUNDARY_EXTRAP = False   !   [Boolean] default = False</span>
<span id="L581">                                ! If true, values at the interfaces of boundary cells are extrapolated instead</span>
<span id="L582">                                ! of piecewise constant</span>
<span id="L583">INIT_BOUNDARY_EXTRAP = False    !   [Boolean] default = False</span>
<span id="L584">                                ! If true, values at the interfaces of boundary cells are extrapolated instead</span>
<span id="L585">                                ! of piecewise constant during initialization.  Defaults to</span>
<span id="L586">                                ! REMAP_BOUNDARY_EXTRAP.</span>
<span id="L587">REMAPPING_USE_OM4_SUBCELLS = True !   [Boolean] default = True</span>
<span id="L588">                                ! This selects the remapping algorithm used in OM4 that does not use the full</span>
<span id="L589">                                ! reconstruction for the top- and lower-most sub-layers, but instead assumes</span>
<span id="L590">                                ! they are always vanished (untrue) and so just uses their edge values. We</span>
<span id="L591">                                ! recommend setting this option to false.</span>
<span id="L592">REMAPPING_ANSWER_DATE = 99991231 ! default = 99991231</span>
<span id="L593">                                ! The vintage of the expressions and order of arithmetic to use for remapping.</span>
<span id="L594">                                ! Values below 20190101 result in the use of older, less accurate expressions</span>
<span id="L595">                                ! that were in use at the end of 2018.  Higher values result in the use of more</span>
<span id="L596">                                ! robust and accurate forms of mathematically equivalent expressions.</span>
<span id="L597">PARTIAL_CELL_VELOCITY_REMAP = False !   [Boolean] default = False</span>
<span id="L598">                                ! If true, use partial cell thicknesses at velocity points that are masked out</span>
<span id="L599">                                ! where they extend below the shallower of the neighboring bathymetry for</span>
<span id="L600">                                ! remapping velocity.</span>
<span id="L601">REMAP_AFTER_INITIALIZATION = True !   [Boolean] default = True</span>
<span id="L602">                                ! If true, applies regridding and remapping immediately after initialization so</span>
<span id="L603">                                ! that the state is ALE consistent. This is a legacy step and should not be</span>
<span id="L604">                                ! needed if the initialization is consistent with the coordinate mode.</span>
<span id="L605">REGRID_USE_DEPTH_BASED_TIME_FILTER = True !   [Boolean] default = True</span>
<span id="L606">                                ! If true, always uses depth-based time filtering code that updates the</span>
<span id="L607">                                ! generated grid using REGRID_TIME_SCALE, REGRID_FILTER_SHALLOW_DEPTH,</span>
<span id="L608">                                ! REGRID_FILTER_DEEP_DEPTH parameters. Setting to True always uses filtering but</span>
<span id="L609">                                ! setting to False bypasses calculations when filter times = 0.</span>
<span id="L610">REGRID_TIME_SCALE = 0.0         !   [s] default = 0.0</span>
<span id="L611">                                ! The time-scale used in blending between the current (old) grid and the target</span>
<span id="L612">                                ! (new) grid. A short time-scale favors the target grid (0. or anything less</span>
<span id="L613">                                ! than DT_THERM) has no memory of the old grid. A very long time-scale makes the</span>
<span id="L614">                                ! model more Lagrangian.</span>
<span id="L615">REGRID_FILTER_SHALLOW_DEPTH = 0.0 !   [m] default = 0.0</span>
<span id="L616">                                ! The depth above which no time-filtering is applied. Above this depth final</span>
<span id="L617">                                ! grid exactly matches the target (new) grid.</span>
<span id="L618">REGRID_FILTER_DEEP_DEPTH = 0.0  !   [m] default = 0.0</span>
<span id="L619">                                ! The depth below which full time-filtering is applied with time-scale</span>
<span id="L620">                                ! REGRID_TIME_SCALE. Between depths REGRID_FILTER_SHALLOW_DEPTH and</span>
<span id="L621">                                ! REGRID_FILTER_DEEP_DEPTH the filter weights adopt a cubic profile.</span>
<span id="L622">REMAP_VEL_MASK_BBL_THICK = -0.001 !   [m] default = -0.001</span>
<span id="L623">                                ! A thickness of a bottom boundary layer below which velocities in thin layers</span>
<span id="L624">                                ! are zeroed out after remapping, following practice with Hybgen remapping, or a</span>
<span id="L625">                                ! negative value to avoid such filtering altogether.</span>
<span id="L626">REMAP_VEL_CONSERVE_KE = False   !   [Boolean] default = False</span>
<span id="L627">                                ! If true, a correction is applied to the baroclinic component of velocity after</span>
<span id="L628">                                ! remapping so that total KE is conserved. KE may not be conserved when</span>
<span id="L629">                                ! (CS%BBL_h_vel_mask &gt; 0.0) .and. (CS%h_vel_mask &gt; 0.0)</span>
<span id="L630"></span>
<span id="L631">! === module MOM_state_initialization ===</span>
<span id="L632">INPUTDIR = &quot;INPUT&quot;              ! default = &quot;.&quot;</span>
<span id="L633">                                ! The directory in which input files are found.</span>
<span id="L634">FATAL_INCONSISTENT_RESTART_TIME = False !   [Boolean] default = False</span>
<span id="L635">                                ! If true and a time_in value is provided to MOM_initialize_state, verify that</span>
<span id="L636">                                ! the time read from a restart file is the same as time_in, and issue a fatal</span>
<span id="L637">                                ! error if it is not.  Otherwise, simply set the time to time_in if present.</span>
<span id="L638">INIT_LAYERS_FROM_Z_FILE = False !   [Boolean] default = False</span>
<span id="L639">                                ! If true, initialize the layer thicknesses, temperatures, and salinities from a</span>
<span id="L640">                                ! Z-space file on a latitude-longitude grid.</span>
<span id="L641">THICKNESS_CONFIG = &quot;coord&quot;      ! default = &quot;uniform&quot;</span>
<span id="L642">                                ! A string that determines how the initial layer thicknesses are specified for a</span>
<span id="L643">                                ! new run:</span>
<span id="L644">                                !     file - read interface heights from the file specified</span>
<span id="L645">                                !       by (THICKNESS_FILE).</span>
<span id="L646">                                !     thickness_file - read thicknesses from the file specified</span>
<span id="L647">                                !       by (THICKNESS_FILE).</span>
<span id="L648">                                !     mass_file - read thicknesses in units of mass per unit area from the file</span>
<span id="L649">                                !       specified by (THICKNESS_FILE).</span>
<span id="L650">                                !     coord - determined by ALE coordinate.</span>
<span id="L651">                                !     uniform - uniform thickness layers evenly distributed</span>
<span id="L652">                                !       between the surface and MAXIMUM_DEPTH.</span>
<span id="L653">                                !     list - read a list of positive interface depths.</span>
<span id="L654">                                !     param - use thicknesses from parameter THICKNESS_INIT_VALUES.</span>
<span id="L655">                                !     DOME - use a slope and channel configuration for the</span>
<span id="L656">                                !       DOME sill-overflow test case.</span>
<span id="L657">                                !     ISOMIP - use a configuration for the</span>
<span id="L658">                                !       ISOMIP test case.</span>
<span id="L659">                                !     benchmark - use the benchmark test case thicknesses.</span>
<span id="L660">                                !     Neverworld - use the Neverworld test case thicknesses.</span>
<span id="L661">                                !     search - search a density profile for the interface</span>
<span id="L662">                                !       densities. This is not yet implemented.</span>
<span id="L663">                                !     circle_obcs - the circle_obcs test case is used.</span>
<span id="L664">                                !     DOME2D - 2D version of DOME initialization.</span>
<span id="L665">                                !     adjustment2d - 2D lock exchange thickness ICs.</span>
<span id="L666">                                !     sloshing - sloshing gravity thickness ICs.</span>
<span id="L667">                                !     seamount - no motion test with seamount ICs.</span>
<span id="L668">                                !     dumbbell - sloshing channel ICs.</span>
<span id="L669">                                !     soliton - Equatorial Rossby soliton.</span>
<span id="L670">                                !     rossby_front - a mixed layer front in thermal wind balance.</span>
<span id="L671">                                !     USER - call a user modified routine.</span>
<span id="L672">TS_CONFIG = &quot;SCM_CVMix_tests&quot;   !</span>
<span id="L673">                                ! A string that determines how the initial temperatures and salinities are</span>
<span id="L674">                                ! specified for a new run:</span>
<span id="L675">                                !     file - read velocities from the file specified</span>
<span id="L676">                                !       by (TS_FILE).</span>
<span id="L677">                                !     fit - find the temperatures that are consistent with</span>
<span id="L678">                                !       the layer densities and salinity S_REF.</span>
<span id="L679">                                !     TS_profile - use temperature and salinity profiles</span>
<span id="L680">                                !       (read from TS_FILE) to set layer densities.</span>
<span id="L681">                                !     benchmark - use the benchmark test case T &amp; S.</span>
<span id="L682">                                !     linear - linear in logical layer space.</span>
<span id="L683">                                !     DOME2D - 2D DOME initialization.</span>
<span id="L684">                                !     ISOMIP - ISOMIP initialization.</span>
<span id="L685">                                !     adjustment2d - 2d lock exchange T/S ICs.</span>
<span id="L686">                                !     sloshing - sloshing mode T/S ICs.</span>
<span id="L687">                                !     seamount - no motion test with seamount ICs.</span>
<span id="L688">                                !     dumbbell - sloshing channel ICs.</span>
<span id="L689">                                !     rossby_front - a mixed layer front in thermal wind balance.</span>
<span id="L690">                                !     SCM_CVMix_tests - used in the SCM CVMix tests.</span>
<span id="L691">                                !     USER - call a user modified routine.</span>
<span id="L692">SCM_TEMP_MLD = 32.0             !   [m] default = 0.0</span>
<span id="L693">                                ! Initial temp mixed layer depth</span>
<span id="L694">SCM_SALT_MLD = 0.0              !   [m] default = 0.0</span>
<span id="L695">                                ! Initial salt mixed layer depth</span>
<span id="L696">SCM_L1_SALT = 35.0              !   [ppt] default = 35.0</span>
<span id="L697">                                ! Layer 2 surface salinity</span>
<span id="L698">SCM_L1_TEMP = 30.0              !   [degC] default = 20.0</span>
<span id="L699">                                ! Layer 1 surface temperature</span>
<span id="L700">SCM_L2_SALT = 35.0              !   [ppt] default = 35.0</span>
<span id="L701">                                ! Layer 2 surface salinity</span>
<span id="L702">SCM_L2_TEMP = 30.0              !   [degC] default = 20.0</span>
<span id="L703">                                ! Layer 2 surface temperature</span>
<span id="L704">SCM_L2_DTDZ = 0.04              !   [C/m] default = 0.0</span>
<span id="L705">                                ! Initial temperature stratification in layer 2</span>
<span id="L706">SCM_L2_DSDZ = 0.0               !   [PPT/m] default = 0.0</span>
<span id="L707">                                ! Initial salinity stratification in layer 2</span>
<span id="L708">SCM_L2_MINTEMP = 4.0            !   [degC] default = 4.0</span>
<span id="L709">                                ! Layer 2 minimum temperature</span>
<span id="L710">DEPRESS_INITIAL_SURFACE = False !   [Boolean] default = False</span>
<span id="L711">                                ! If true,  depress the initial surface to avoid huge tsunamis when a large</span>
<span id="L712">                                ! surface pressure is applied.</span>
<span id="L713">TRIM_IC_FOR_P_SURF = False      !   [Boolean] default = False</span>
<span id="L714">                                ! If true, cuts way the top of the column for initial conditions at the depth</span>
<span id="L715">                                ! where the hydrostatic pressure matches the imposed surface pressure which is</span>
<span id="L716">                                ! read from file.</span>
<span id="L717">REGRID_ACCELERATE_INIT = False  !   [Boolean] default = False</span>
<span id="L718">                                ! If true, runs REGRID_ACCELERATE_ITERATIONS iterations of the regridding</span>
<span id="L719">                                ! algorithm to push the initial grid to be consistent with the initial</span>
<span id="L720">                                ! condition. Useful only for state-based and iterative coordinates.</span>
<span id="L721">VELOCITY_CONFIG = &quot;zero&quot;        ! default = &quot;zero&quot;</span>
<span id="L722">                                ! A string that determines how the initial velocities are specified for a new</span>
<span id="L723">                                ! run:</span>
<span id="L724">                                !     file - read velocities from the file specified</span>
<span id="L725">                                !       by (VELOCITY_FILE).</span>
<span id="L726">                                !     zero - the fluid is initially at rest.</span>
<span id="L727">                                !     uniform - the flow is uniform (determined by</span>
<span id="L728">                                !       parameters INITIAL_U_CONST and INITIAL_V_CONST).</span>
<span id="L729">                                !     rossby_front - a mixed layer front in thermal wind balance.</span>
<span id="L730">                                !     soliton - Equatorial Rossby soliton.</span>
<span id="L731">                                !     USER - call a user modified routine.</span>
<span id="L732">ODA_INCUPD = False              !   [Boolean] default = False</span>
<span id="L733">                                ! If true, oda incremental updates will be applied everywhere in the domain.</span>
<span id="L734">SPONGE = False                  !   [Boolean] default = False</span>
<span id="L735">                                ! If true, sponges may be applied anywhere in the domain. The exact location and</span>
<span id="L736">                                ! properties of those sponges are specified via SPONGE_CONFIG.</span>
<span id="L737"></span>
<span id="L738">! === module MOM_diag_mediator ===</span>
<span id="L739">NUM_DIAG_COORDS = 1             ! default = 1</span>
<span id="L740">                                ! The number of diagnostic vertical coordinates to use. For each coordinate, an</span>
<span id="L741">                                ! entry in DIAG_COORDS must be provided.</span>
<span id="L742">DIAG_REMAPPING_USE_OM4_SUBCELLS = True !   [Boolean] default = True</span>
<span id="L743">                                ! If true, use the OM4 remapping-via-subcells algorithm for diagnostics. See</span>
<span id="L744">                                ! REMAPPING_USE_OM4_SUBCELLS for details. We recommend setting this option to</span>
<span id="L745">                                ! false.</span>
<span id="L746">USE_INDEX_DIAGNOSTIC_AXES = False !   [Boolean] default = False</span>
<span id="L747">                                ! If true, use a grid index coordinate convention for diagnostic axes.</span>
<span id="L748">SYMMETRIC_DOWNSAMPLE_SUMS = False !   [Boolean] default = False</span>
<span id="L749">                                ! If true, use rotationally symmetric sums when downsampling diagnostics.</span>
<span id="L750">DIAG_COORDS = &quot;z Z ZSTAR&quot;       ! default = &quot;z Z ZSTAR&quot;</span>
<span id="L751">                                ! A list of string tuples associating diag_table modules to a coordinate</span>
<span id="L752">                                ! definition used for diagnostics. Each string is of the form &quot;MODULE_SUFFIX</span>
<span id="L753">                                ! PARAMETER_SUFFIX COORDINATE_NAME&quot;.</span>
<span id="L754">DIAG_MISVAL = 1.0E+20           !   [various] default = 1.0E+20</span>
<span id="L755">                                ! Set the default missing value to use for diagnostics.</span>
<span id="L756">DIAG_AS_CHKSUM = False          !   [Boolean] default = False</span>
<span id="L757">                                ! Instead of writing diagnostics to the diag manager, write a text file</span>
<span id="L758">                                ! containing the checksum (bitcount) of the array.</span>
<span id="L759">NUM_DIAG_DOWNSAMP_LEV = 0       ! default = 0</span>
<span id="L760">                                ! The number of diagnostic downsample levels to use. For each level, an entry in</span>
<span id="L761">                                ! DIAG_DOWNSAMP_LEV must be provided.</span>
<span id="L762">AVAILABLE_DIAGS_FILE = &quot;available_diags.000000&quot; ! default = &quot;available_diags.000000&quot;</span>
<span id="L763">                                ! A file into which to write a list of all available ocean diagnostics that can</span>
<span id="L764">                                ! be included in a diag_table.</span>
<span id="L765">DIAG_COORD_DEF_Z = &quot;WOA09&quot;      ! default = &quot;WOA09&quot;</span>
<span id="L766">                                ! Determines how to specify the coordinate resolution. Valid options are:</span>
<span id="L767">                                !  PARAM       - use the vector-parameter DIAG_COORD_RES_Z</span>
<span id="L768">                                !  UNIFORM[:N] - uniformly distributed</span>
<span id="L769">                                !  FILE:string - read from a file. The string specifies</span>
<span id="L770">                                !                the filename and variable name, separated</span>
<span id="L771">                                !                by a comma or space, e.g. FILE:lev.nc,dz</span>
<span id="L772">                                !                or FILE:lev.nc,interfaces=zw</span>
<span id="L773">                                !  WOA09[:N]   - the WOA09 vertical grid (approximately)</span>
<span id="L774">                                !  WOA09INT[:N] - layers spanned by the WOA09 depths</span>
<span id="L775">                                !  WOA23INT[:N] - layers spanned by the WOA23 depths</span>
<span id="L776">                                !  FNC1:string - FNC1:dz_min,H_total,power,precision</span>
<span id="L777">                                !  HYBRID:string - read from a file. The string specifies</span>
<span id="L778">                                !                the filename and two variable names, separated</span>
<span id="L779">                                !                by a comma or space, for sigma-2 and dz.</span>
<span id="L780">                                !                e.g. HYBRID:vgrid.nc,sigma2,dz</span>
<span id="L781">                                !  HYBRID_3D:string - read from a file. The string specifies</span>
<span id="L782">                                !                the filename and two 3D variable names, separated</span>
<span id="L783">                                !                by a comma or space, for sigma-2 and dz. The</span>
<span id="L784">                                !                latter can be FNC1:string which is used everywhere.</span>
<span id="L785">                                !                e.g. HYBRID_3D:vgrid.nc,sigma2,dz</span>
<span id="L786">                                !  HYBRID_MAP:string - read from a file. The string specifies</span>
<span id="L787">                                !                the filename and three variable names, separated</span>
<span id="L788">                                !                by a comma or space, for map, sigma-2 and dz.</span>
<span id="L789">                                !                Map is a spatial index array with, maxval(map)=N,</span>
<span id="L790">                                !                and the others are 2D arrays containing N profiles.</span>
<span id="L791">                                !                Map typically contains integer values, but it can</span>
<span id="L792">                                !                contain real values, I+w, which imply using</span>
<span id="L793">                                !                the weighted sum of profiles I and I+1.</span>
<span id="L794">                                !                Dz can be FNC1:string which is used everywhere.</span>
<span id="L795">                                !                e.g. HYBRID_MAP:vgrid.nc,map,sigma2,dz</span>
<span id="L796"></span>
<span id="L797">! === module MOM_MEKE ===</span>
<span id="L798">USE_MEKE = False                !   [Boolean] default = False</span>
<span id="L799">                                ! If true, turns on the MEKE scheme which calculates a sub-grid mesoscale eddy</span>
<span id="L800">                                ! kinetic energy budget.</span>
<span id="L801"></span>
<span id="L802">! === module MOM_lateral_mixing_coeffs ===</span>
<span id="L803">USE_VARIABLE_MIXING = False     !   [Boolean] default = False</span>
<span id="L804">                                ! If true, the variable mixing code will be called.  This allows diagnostics to</span>
<span id="L805">                                ! be created even if the scheme is not used.  If KHTR_SLOPE_CFF&gt;0 or</span>
<span id="L806">                                ! KhTh_Slope_Cff&gt;0, this is set to true regardless of what is in the parameter</span>
<span id="L807">                                ! file.</span>
<span id="L808">USE_VISBECK = False             !   [Boolean] default = False</span>
<span id="L809">                                ! If true, use the Visbeck et al. (1997) formulation for</span>
<span id="L810">                                ! thickness diffusivity.</span>
<span id="L811">RESOLN_SCALED_KH = False        !   [Boolean] default = False</span>
<span id="L812">                                ! If true, the Laplacian lateral viscosity is scaled away when the first</span>
<span id="L813">                                ! baroclinic deformation radius is well resolved.</span>
<span id="L814">DEPTH_SCALED_KHTH = False       !   [Boolean] default = False</span>
<span id="L815">                                ! If true, KHTH is scaled away when the depth is shallower than a reference</span>
<span id="L816">                                ! depth: KHTH = MIN(1,H/H0)**N * KHTH, where H0 is a reference depth, controlled</span>
<span id="L817">                                ! via DEPTH_SCALED_KHTH_H0, and the exponent (N) is controlled via</span>
<span id="L818">                                ! DEPTH_SCALED_KHTH_EXP.</span>
<span id="L819">RESOLN_SCALED_KHTH = False      !   [Boolean] default = False</span>
<span id="L820">                                ! If true, the interface depth diffusivity is scaled away when the first</span>
<span id="L821">                                ! baroclinic deformation radius is well resolved.</span>
<span id="L822">RESOLN_SCALED_KHTR = False      !   [Boolean] default = False</span>
<span id="L823">                                ! If true, the epipycnal tracer diffusivity is scaled away when the first</span>
<span id="L824">                                ! baroclinic deformation radius is well resolved.</span>
<span id="L825">RESOLN_USE_EBT = False          !   [Boolean] default = False</span>
<span id="L826">                                ! If true, uses the equivalent barotropic wave speed instead of first baroclinic</span>
<span id="L827">                                ! wave for calculating the resolution function.</span>
<span id="L828">BACKSCAT_EBT_POWER = 0.0        !   [nondim] default = 0.0</span>
<span id="L829">                                ! Power to raise EBT vertical structure to when backscatter has vertical</span>
<span id="L830">                                ! structure.</span>
<span id="L831">BS_USE_SQG_STRUCT = False       !   [Boolean] default = False</span>
<span id="L832">                                ! If true, the SQG vertical structure is used for backscatter on the condition</span>
<span id="L833">                                ! that BS_EBT_power=0</span>
<span id="L834">KHTH_USE_EBT_STRUCT = False     !   [Boolean] default = False</span>
<span id="L835">                                ! If true, uses the equivalent barotropic structure as the vertical structure of</span>
<span id="L836">                                ! thickness diffusivity.</span>
<span id="L837">KHTH_USE_SQG_STRUCT = False     !   [Boolean] default = False</span>
<span id="L838">                                ! If true, uses the surface quasigeostrophic structure as the vertical structure</span>
<span id="L839">                                ! of thickness diffusivity.</span>
<span id="L840">KHTR_USE_EBT_STRUCT = False     !   [Boolean] default = False</span>
<span id="L841">                                ! If true, uses the equivalent barotropic structure as the vertical structure of</span>
<span id="L842">                                ! tracer diffusivity.</span>
<span id="L843">KHTR_USE_SQG_STRUCT = False     !   [Boolean] default = False</span>
<span id="L844">                                ! If true, uses the surface quasigeostrophic structure as the vertical structure</span>
<span id="L845">                                ! of tracer diffusivity.</span>
<span id="L846">KD_GL90_USE_EBT_STRUCT = False  !   [Boolean] default = False</span>
<span id="L847">                                ! If true, uses the equivalent barotropic structure as the vertical structure of</span>
<span id="L848">                                ! diffusivity in the GL90 scheme.</span>
<span id="L849">KD_GL90_USE_SQG_STRUCT = False  !   [Boolean] default = False</span>
<span id="L850">                                ! If true, uses the equivalent barotropic structure as the vertical structure of</span>
<span id="L851">                                ! diffusivity in the GL90 scheme.</span>
<span id="L852">KHTH_SLOPE_CFF = 0.0            !   [nondim] default = 0.0</span>
<span id="L853">                                ! The nondimensional coefficient in the Visbeck formula for the interface depth</span>
<span id="L854">                                ! diffusivity</span>
<span id="L855">KHTR_SLOPE_CFF = 0.0            !   [nondim] default = 0.0</span>
<span id="L856">                                ! The nondimensional coefficient in the Visbeck formula for the epipycnal tracer</span>
<span id="L857">                                ! diffusivity</span>
<span id="L858">USE_STORED_SLOPES = False       !   [Boolean] default = False</span>
<span id="L859">                                ! If true, the isopycnal slopes are calculated once and stored for re-use. This</span>
<span id="L860">                                ! uses more memory but avoids calling the equation of state more times than</span>
<span id="L861">                                ! should be necessary.</span>
<span id="L862">VERY_SMALL_FREQUENCY = 1.0E-17  !   [s-1] default = 1.0E-17</span>
<span id="L863">                                ! A miniscule frequency that is used to avoid division by 0.  The default value</span>
<span id="L864">                                ! is roughly (pi / (the age of the universe)).</span>
<span id="L865">USE_STANLEY_ISO = False         !   [Boolean] default = False</span>
<span id="L866">                                ! If true, turn on Stanley SGS T variance parameterization in isopycnal slope</span>
<span id="L867">                                ! code.</span>
<span id="L868">KD_SMOOTH = 1.0E-06             !   [m2 s-1] default = 1.0E-06</span>
<span id="L869">                                ! A diapycnal diffusivity that is used to interpolate more sensible values of T</span>
<span id="L870">                                ! &amp; S into thin layers.</span>
<span id="L871">USE_QG_LEITH_GM = False         !   [Boolean] default = False</span>
<span id="L872">                                ! If true, use the QG Leith viscosity as the GM coefficient.</span>
<span id="L873"></span>
<span id="L874">! === module MOM_set_visc ===</span>
<span id="L875">SET_VISC_ANSWER_DATE = 20260703 ! default = 20260703</span>
<span id="L876">                                ! The vintage of the order of arithmetic and expressions in the set viscosity</span>
<span id="L877">                                ! calculations.  Values below 20190101 recover the answers from the end of 2018,</span>
<span id="L878">                                ! while higher values use updated and more robust forms of the same expressions.</span>
<span id="L879">                                ! Values below 20260704 use the non-reproducible power operator in place of</span>
<span id="L880">                                ! cuberoot() when finding the open distances with CHANNEL_DRAG.</span>
<span id="L881">BOTTOMDRAGLAW = True            !   [Boolean] default = True</span>
<span id="L882">                                ! If true, the bottom stress is calculated with a drag law of the form</span>
<span id="L883">                                ! c_drag*|u|*u. The velocity magnitude may be an assumed value or it may be</span>
<span id="L884">                                ! based on the actual velocity in the bottommost HBBL, depending on LINEAR_DRAG.</span>
<span id="L885">DRAG_AS_BODY_FORCE = False      !   [Boolean] default = False</span>
<span id="L886">                                ! If true, the bottom stress is imposed as an explicit body force applied over a</span>
<span id="L887">                                ! fixed distance from the bottom, rather than as an implicit calculation based</span>
<span id="L888">                                ! on an enhanced near-bottom viscosity. The thickness of the bottom boundary</span>
<span id="L889">                                ! layer is HBBL.</span>
<span id="L890">CHANNEL_DRAG = False            !   [Boolean] default = False</span>
<span id="L891">                                ! If true, the bottom drag is exerted directly on each layer proportional to the</span>
<span id="L892">                                ! fraction of the bottom it overlies.</span>
<span id="L893">LINEAR_DRAG = False             !   [Boolean] default = False</span>
<span id="L894">                                ! If LINEAR_DRAG and BOTTOMDRAGLAW are defined the drag law is</span>
<span id="L895">                                ! cdrag*DRAG_BG_VEL*u.</span>
<span id="L896">DYNAMIC_VISCOUS_ML = False      !   [Boolean] default = False</span>
<span id="L897">                                ! If true, use a bulk Richardson number criterion to determine the mixed layer</span>
<span id="L898">                                ! thickness for viscosity.</span>
<span id="L899">OMEGA = 7.2921E-05              !   [s-1] default = 7.2921E-05</span>
<span id="L900">                                ! The rotation rate of the earth.</span>
<span id="L901">HBBL = 10.0                     !   [m]</span>
<span id="L902">                                ! The thickness of a bottom boundary layer with a viscosity increased by</span>
<span id="L903">                                ! KV_EXTRA_BBL if BOTTOMDRAGLAW is not defined, or the thickness over which</span>
<span id="L904">                                ! near-bottom velocities are averaged for the drag law if BOTTOMDRAGLAW is</span>
<span id="L905">                                ! defined but LINEAR_DRAG is not.</span>
<span id="L906">CDRAG = 0.003                   !   [nondim] default = 0.003</span>
<span id="L907">                                ! CDRAG is the drag coefficient relating the magnitude of the velocity field to</span>
<span id="L908">                                ! the bottom stress. CDRAG is only used if BOTTOMDRAGLAW is defined.</span>
<span id="L909">CDRAG_MAP = False               !   [Boolean] default = False</span>
<span id="L910">                                ! If true, apply a spatially varying scaling factor to CDRAG, specified by</span>
<span id="L911">                                ! CDRAG_VAR in CDRAG_FILE.</span>
<span id="L912">BBL_USE_TIDAL_BG = False        !   [Boolean] default = False</span>
<span id="L913">                                ! Flag to use the tidal RMS amplitude in place of constant background velocity</span>
<span id="L914">                                ! for computing u* in the BBL. This flag is only used when BOTTOMDRAGLAW is true</span>
<span id="L915">                                ! and LINEAR_DRAG is false.</span>
<span id="L916">DRAG_BG_VEL = 0.0               !   [m s-1] default = 0.0</span>
<span id="L917">                                ! DRAG_BG_VEL is either the assumed bottom velocity (with LINEAR_DRAG) or an</span>
<span id="L918">                                ! unresolved  velocity that is combined with the resolved velocity to estimate</span>
<span id="L919">                                ! the velocity magnitude.  DRAG_BG_VEL is only used when BOTTOMDRAGLAW is</span>
<span id="L920">                                ! defined.</span>
<span id="L921">BBL_USE_EOS = True              !   [Boolean] default = True</span>
<span id="L922">                                ! If true, use the equation of state in determining the properties of the bottom</span>
<span id="L923">                                ! boundary layer.  Otherwise use the layer target potential densities.  The</span>
<span id="L924">                                ! default of this parameter is the value of USE_EOS.</span>
<span id="L925">BBL_THICK_MIN = 0.0             !   [m] default = 0.0</span>
<span id="L926">                                ! The minimum bottom boundary layer thickness that can be used with</span>
<span id="L927">                                ! BOTTOMDRAGLAW. This might be Kv/(cdrag*drag_bg_vel) to give Kv as the minimum</span>
<span id="L928">                                ! near-bottom viscosity.</span>
<span id="L929">HTBL_SHELF_MIN = 0.0            !   [m] default = 0.0</span>
<span id="L930">                                ! The minimum top boundary layer thickness that can be used with BOTTOMDRAGLAW.</span>
<span id="L931">                                ! This might be Kv/(cdrag*drag_bg_vel) to give Kv as the minimum near-top</span>
<span id="L932">                                ! viscosity.</span>
<span id="L933">HTBL_SHELF = 10.0               !   [m] default = 10.0</span>
<span id="L934">                                ! The thickness over which near-surface velocities are averaged for the drag law</span>
<span id="L935">                                ! under an ice shelf.  By default this is the same as HBBL</span>
<span id="L936">KV = 1.0E-06                    !   [m2 s-1]</span>
<span id="L937">                                ! The background kinematic viscosity in the interior. The molecular value, ~1e-6</span>
<span id="L938">                                ! m2 s-1, may be used.</span>
<span id="L939">KV_BBL_MIN = 1.0E-06            !   [m2 s-1] default = 1.0E-06</span>
<span id="L940">                                ! The minimum viscosities in the bottom boundary layer.</span>
<span id="L941">KV_TBL_MIN = 1.0E-06            !   [m2 s-1] default = 1.0E-06</span>
<span id="L942">                                ! The minimum viscosities in the top boundary layer.</span>
<span id="L943">CORRECT_BBL_BOUNDS = False      !   [Boolean] default = False</span>
<span id="L944">                                ! If true, uses the correct bounds on the BBL thickness and viscosity so that</span>
<span id="L945">                                ! the bottom layer feels the intended drag.</span>
<span id="L946"></span>
<span id="L947">! === module MOM_thickness_diffuse ===</span>
<span id="L948">USE_THICKNESS_DIFFUSE_ANN = False !   [Boolean] default = False</span>
<span id="L949">                                ! If true, use the ANN to compute the mesoscale streamfunction for thickness</span>
<span id="L950">                                ! diffusivity.</span>
<span id="L951">KHTH = 0.0                      !   [m2 s-1] default = 0.0</span>
<span id="L952">                                ! The background horizontal thickness diffusivity.</span>
<span id="L953">READ_KHTH = False               !   [Boolean] default = False</span>
<span id="L954">                                ! If true, read a file (given by KHTH_FILE) containing the spatially varying</span>
<span id="L955">                                ! horizontal isopycnal height diffusivity.</span>
<span id="L956">KHTH_MIN = 0.0                  !   [m2 s-1] default = 0.0</span>
<span id="L957">                                ! The minimum horizontal thickness diffusivity.</span>
<span id="L958">KHTH_MAX = 0.0                  !   [m2 s-1] default = 0.0</span>
<span id="L959">                                ! The maximum horizontal thickness diffusivity.</span>
<span id="L960">KHTH_MAX_CFL = 0.8              !   [nondimensional] default = 0.8</span>
<span id="L961">                                ! The maximum value of the local diffusive CFL ratio that is permitted for the</span>
<span id="L962">                                ! thickness diffusivity. 1.0 is the marginally unstable value in a pure layered</span>
<span id="L963">                                ! model, but much smaller numbers (e.g. 0.1) seem to work better for ALE-based</span>
<span id="L964">                                ! models.</span>
<span id="L965">KH_ETA_CONST = 0.0              !   [m2 s-1] default = 0.0</span>
<span id="L966">                                ! The background horizontal diffusivity of the interface heights (without</span>
<span id="L967">                                ! considering the layer density structure).  If diffusive CFL limits are</span>
<span id="L968">                                ! encountered, the diffusivities of the isopycnals and the interfaces heights</span>
<span id="L969">                                ! are scaled back proportionately.</span>
<span id="L970">KH_ETA_VEL_SCALE = 0.0          !   [m s-1] default = 0.0</span>
<span id="L971">                                ! A velocity scale that is multiplied by the grid spacing to give a contribution</span>
<span id="L972">                                ! to the horizontal diffusivity of the interface heights (without considering</span>
<span id="L973">                                ! the layer density structure).</span>
<span id="L974">DETANGLE_INTERFACES = False     !   [Boolean] default = False</span>
<span id="L975">                                ! If defined add 3-d structured enhanced interface height diffusivities to</span>
<span id="L976">                                ! horizontally smooth jagged layers.</span>
<span id="L977">KHTH_SLOPE_MAX = 0.01           !   [nondim] default = 0.01</span>
<span id="L978">                                ! A slope beyond which the calculated isopycnal slope is not reliable and is</span>
<span id="L979">                                ! scaled away.</span>
<span id="L980">KHTH_USE_FGNV_STREAMFUNCTION = False !   [Boolean] default = False</span>
<span id="L981">                                ! If true, use the streamfunction formulation of Ferrari et al., 2010, which</span>
<span id="L982">                                ! effectively emphasizes graver vertical modes by smoothing in the vertical.</span>
<span id="L983">USE_STANLEY_GM = False          !   [Boolean] default = False</span>
<span id="L984">                                ! If true, turn on Stanley SGS T variance parameterization in GM code.</span>
<span id="L985">MEKE_GM_SRC_ALT = False         !   [Boolean] default = False</span>
<span id="L986">                                ! If true, use the GM energy conversion form S^2*N^2*kappa rather than the</span>
<span id="L987">                                ! streamfunction for the GM source term.</span>
<span id="L988">MEKE_GEOMETRIC = False          !   [Boolean] default = False</span>
<span id="L989">                                ! If true, uses the GM coefficient formulation from the GEOMETRIC framework</span>
<span id="L990">                                ! (Marshall et al., 2012).</span>
<span id="L991">USE_GME = False                 !   [Boolean] default = False</span>
<span id="L992">                                ! If true, use the GM+E backscatter scheme in association with the Gent and</span>
<span id="L993">                                ! McWilliams parameterization.</span>
<span id="L994">USE_GM_WORK_BUG = False         !   [Boolean] default = False</span>
<span id="L995">                                ! If true, compute the top-layer work tendency on the u-grid with the incorrect</span>
<span id="L996">                                ! sign, for legacy reproducibility.</span>
<span id="L997"></span>
<span id="L998">! === module MOM_stoch_eos ===</span>
<span id="L999">STOCH_EOS = False               !   [Boolean] default = False</span>
<span id="L1000">                                ! If true, computes stochastic perturbations that can be applied to the EOS in</span>
<span id="L1001">                                ! various places.</span>
<span id="L1002">STANLEY_COEFF = -1.0            !   [nondim] default = -1.0</span>
<span id="L1003">                                ! Coefficient correlating the temperature gradient and SGS T variance.</span>
<span id="L1004"></span>
<span id="L1005">! === module MOM_dynamics_split_RK2 ===</span>
<span id="L1006">TIDES = False                   !   [Boolean] default = False</span>
<span id="L1007">                                ! If true, apply tidal momentum forcing.</span>
<span id="L1008">CALCULATE_SAL = False           !   [Boolean] default = False</span>
<span id="L1009">                                ! If true, calculate self-attraction and loading.</span>
<span id="L1010">USE_HA = False                  !   [Boolean] default = False</span>
<span id="L1011">                                ! If true, perform inline harmonic analysis.</span>
<span id="L1012">BE = 0.6                        !   [nondim] default = 0.6</span>
<span id="L1013">                                ! If SPLIT is true, BE determines the relative weighting of a 2nd-order</span>
<span id="L1014">                                ! Runga-Kutta baroclinic time stepping scheme (0.5) and a backward Euler scheme</span>
<span id="L1015">                                ! (1) that is used for the Coriolis and inertial terms.  BE may be from 0.5 to</span>
<span id="L1016">                                ! 1, but instability may occur near 0.5. BE is also applicable if SPLIT is false</span>
<span id="L1017">                                ! and USE_RK2 is true.</span>
<span id="L1018">BEGW = 0.0                      !   [nondim] default = 0.0</span>
<span id="L1019">                                ! If SPLIT is true, BEGW is a number from 0 to 1 that controls the extent to</span>
<span id="L1020">                                ! which the treatment of gravity waves is forward-backward (0) or simulated</span>
<span id="L1021">                                ! backward Euler (1).  0 is almost always used. If SPLIT is false and USE_RK2 is</span>
<span id="L1022">                                ! true, BEGW can be between 0 and 0.5 to damp gravity waves.</span>
<span id="L1023">SET_DTBT_USE_BT_CONT = False    !   [Boolean] default = False</span>
<span id="L1024">                                ! If true, use BT_CONT to calculate DTBT if possible.</span>
<span id="L1025">SPLIT_BOTTOM_STRESS = False     !   [Boolean] default = False</span>
<span id="L1026">                                ! If true, provide the bottom stress calculated by the vertical viscosity to the</span>
<span id="L1027">                                ! barotropic solver.</span>
<span id="L1028">BT_USE_LAYER_FLUXES = True      !   [Boolean] default = True</span>
<span id="L1029">                                ! If true, use the summed layered fluxes plus an adjustment due to the change in</span>
<span id="L1030">                                ! the barotropic velocity in the barotropic continuity equation.</span>
<span id="L1031">BT_ADJ_CORR_MASS_SRC = True     !   [Boolean] default = True</span>
<span id="L1032">                                ! If true, recalculates the barotropic mass source after predictor step. This</span>
<span id="L1033">                                ! should make little difference in the deep ocean but appears to help for</span>
<span id="L1034">                                ! vanished layers. If false, uses the same mass source as from the predictor</span>
<span id="L1035">                                ! step.</span>
<span id="L1036">STORE_CORIOLIS_ACCEL = True     !   [Boolean] default = True</span>
<span id="L1037">                                ! If true, calculate the Coriolis accelerations at the end of each timestep for</span>
<span id="L1038">                                ! use in the predictor step of the next split RK2 timestep.</span>
<span id="L1039">FPMIX = False                   !   [Boolean] default = False</span>
<span id="L1040">                                ! If true, add non-local momentum flux increments and diffuse down the Eulerian</span>
<span id="L1041">                                ! gradient.</span>
<span id="L1042">VISC_REM_BUG = False            !   [Boolean] default = False</span>
<span id="L1043">                                ! If true, visc_rem_[uv] in split mode is incorrectly calculated or accounted</span>
<span id="L1044">                                ! for in two places. This parameter controls the defaults of two individual</span>
<span id="L1045">                                ! flags, VISC_REM_TIMESTEP_BUG in MOM_dynamics_split_RK2(b) and</span>
<span id="L1046">                                ! VISC_REM_BT_WEIGHT_BUG in MOM_barotropic.</span>
<span id="L1047">VISC_REM_TIMESTEP_BUG = False   !   [Boolean] default = False</span>
<span id="L1048">                                ! If true, recover a bug that uses dt_pred rather than dt in vertvisc_remnant()</span>
<span id="L1049">                                ! at the end of predictor stage for the following continuity() and btstep()</span>
<span id="L1050">                                ! calls in the corrector step. Default of this flag is set by VISC_REM_BUG</span>
<span id="L1051"></span>
<span id="L1052">! === module MOM_continuity_PPM ===</span>
<span id="L1053">MONOTONIC_CONTINUITY = False    !   [Boolean] default = False</span>
<span id="L1054">                                ! If true, CONTINUITY_PPM uses the Colella and Woodward monotonic limiter.  The</span>
<span id="L1055">                                ! default (false) is to use a simple positive definite limiter.</span>
<span id="L1056">SIMPLE_2ND_PPM_CONTINUITY = False !   [Boolean] default = False</span>
<span id="L1057">                                ! If true, CONTINUITY_PPM uses a simple 2nd order (arithmetic mean)</span>
<span id="L1058">                                ! interpolation of the edge values. This may give better PV conservation</span>
<span id="L1059">                                ! properties. While it formally reduces the accuracy of the continuity solver</span>
<span id="L1060">                                ! itself in the strongly advective limit, it does not reduce the overall order</span>
<span id="L1061">                                ! of accuracy of the dynamic core.</span>
<span id="L1062">UPWIND_1ST_CONTINUITY = False   !   [Boolean] default = False</span>
<span id="L1063">                                ! If true, CONTINUITY_PPM becomes a 1st-order upwind continuity solver.  This</span>
<span id="L1064">                                ! scheme is highly diffusive but may be useful for debugging or in single-column</span>
<span id="L1065">                                ! mode where its minimal stencil is useful.</span>
<span id="L1066">ETA_TOLERANCE = 4.0E-09         !   [m] default = 4.0E-09</span>
<span id="L1067">                                ! The tolerance for the differences between the barotropic and baroclinic</span>
<span id="L1068">                                ! estimates of the sea surface height due to the fluxes through each face.  The</span>
<span id="L1069">                                ! total tolerance for SSH is 4 times this value.  The default is</span>
<span id="L1070">                                ! 0.5*NK*ANGSTROM, and this should not be set less than about</span>
<span id="L1071">                                ! 10^-15*MAXIMUM_DEPTH.</span>
<span id="L1072">VELOCITY_TOLERANCE = 3.0E+08    !   [m s-1] default = 3.0E+08</span>
<span id="L1073">                                ! The tolerance for barotropic velocity discrepancies between the barotropic</span>
<span id="L1074">                                ! solution and  the sum of the layer thicknesses.</span>
<span id="L1075">CONT_PPM_AGGRESS_ADJUST = False !   [Boolean] default = False</span>
<span id="L1076">                                ! If true, allow the adjusted velocities to have a relative CFL change up to</span>
<span id="L1077">                                ! 0.5.</span>
<span id="L1078">CONT_PPM_VOLUME_BASED_CFL = False !   [Boolean] default = False</span>
<span id="L1079">                                ! If true, use the ratio of the open face lengths to the tracer cell areas when</span>
<span id="L1080">                                ! estimating CFL numbers.  The default is set by CONT_PPM_AGGRESS_ADJUST.</span>
<span id="L1081">CONTINUITY_CFL_LIMIT = 0.5      !   [nondim] default = 0.5</span>
<span id="L1082">                                ! The maximum CFL of the adjusted velocities.</span>
<span id="L1083">CONT_PPM_BETTER_ITER = True     !   [Boolean] default = True</span>
<span id="L1084">                                ! If true, stop corrective iterations using a velocity based criterion and only</span>
<span id="L1085">                                ! stop if the iteration is better than all predecessors.</span>
<span id="L1086">CONT_PPM_USE_VISC_REM_MAX = True !   [Boolean] default = True</span>
<span id="L1087">                                ! If true, use more appropriate limiting bounds for corrections in strongly</span>
<span id="L1088">                                ! viscous columns.</span>
<span id="L1089">CONT_PPM_MARGINAL_FACE_AREAS = True !   [Boolean] default = True</span>
<span id="L1090">                                ! If true, use the marginal face areas from the continuity solver for use as the</span>
<span id="L1091">                                ! weights in the barotropic solver. Otherwise use the transport averaged areas.</span>
<span id="L1092">CONT_USE_H_MARG_MIN = False     !   [Boolean] default = False</span>
<span id="L1093">                                ! If true, the marginal thickness used and returned from continuity is bounded</span>
<span id="L1094">                                ! from below by a sub-roundoff value.  Otherwise the minimum is a large negative</span>
<span id="L1095">                                ! value to recreate previous answers.</span>
<span id="L1096"></span>
<span id="L1097">! === module MOM_CoriolisAdv ===</span>
<span id="L1098">NOSLIP = False                  !   [Boolean] default = False</span>
<span id="L1099">                                ! If true, no slip boundary conditions are used; otherwise free slip boundary</span>
<span id="L1100">                                ! conditions are assumed. The implementation of the free slip BCs on a C-grid is</span>
<span id="L1101">                                ! much cleaner than the no slip BCs. The use of free slip BCs is strongly</span>
<span id="L1102">                                ! encouraged, and no slip BCs are not used with the biharmonic viscosity.</span>
<span id="L1103">CORIOLIS_EN_DIS = False         !   [Boolean] default = False</span>
<span id="L1104">                                ! If true, two estimates of the thickness fluxes are used to estimate the</span>
<span id="L1105">                                ! Coriolis term, and the one that dissipates energy relative to the other one is</span>
<span id="L1106">                                ! used.</span>
<span id="L1107">CORIOLIS_SCHEME = &quot;SADOURNY75_ENERGY&quot; ! default = &quot;SADOURNY75_ENERGY&quot;</span>
<span id="L1108">                                ! CORIOLIS_SCHEME selects the discretization for the Coriolis terms. Valid</span>
<span id="L1109">                                ! values are:</span>
<span id="L1110">                                !    SADOURNY75_ENERGY - Sadourny, 1975; energy cons.</span>
<span id="L1111">                                !    ARAKAWA_HSU90     - Arakawa &amp; Hsu, 1990</span>
<span id="L1112">                                !    SADOURNY75_ENSTRO - Sadourny, 1975; enstrophy cons.</span>
<span id="L1113">                                !    ARAKAWA_LAMB81    - Arakawa &amp; Lamb, 1981; En. + Enst.</span>
<span id="L1114">                                !    ARAKAWA_LAMB_BLEND - A blend of Arakawa &amp; Lamb with</span>
<span id="L1115">                                !                         Arakawa &amp; Hsu and Sadourny energy</span>
<span id="L1116">                                !    WENOVI5TH_PV_ENSTRO   - 5th-order WENO PV enstrophy</span>
<span id="L1117">                                !    WENOVI3RD_PV_ENSTRO   - 3rd-order WENO PV enstrophy</span>
<span id="L1118">                                !    WENOVI7TH_PV_ENSTRO  - 7th-order WENO PV enstrophy</span>
<span id="L1119">BOUND_CORIOLIS = False          !   [Boolean] default = False</span>
<span id="L1120">                                ! If true, the Coriolis terms at u-points are bounded by the four estimates of</span>
<span id="L1121">                                ! (f+rv)v from the four neighboring v-points, and similarly at v-points.  This</span>
<span id="L1122">                                ! option would have no effect on the SADOURNY Coriolis scheme if it were</span>
<span id="L1123">                                ! possible to use centered difference thickness fluxes.</span>
<span id="L1124">KE_SCHEME = &quot;KE_ARAKAWA&quot;        ! default = &quot;KE_ARAKAWA&quot;</span>
<span id="L1125">                                ! KE_SCHEME selects the discretization for acceleration due to the kinetic</span>
<span id="L1126">                                ! energy gradient. Valid values are:</span>
<span id="L1127">                                !    KE_ARAKAWA, KE_SIMPLE_GUDONOV, KE_GUDONOV, KE_UP3</span>
<span id="L1128">PV_ADV_SCHEME = &quot;PV_ADV_CENTERED&quot; ! default = &quot;PV_ADV_CENTERED&quot;</span>
<span id="L1129">                                ! PV_ADV_SCHEME selects the discretization for PV advection. Valid values are:</span>
<span id="L1130">                                !    PV_ADV_CENTERED - centered (aka Sadourny, 75)</span>
<span id="L1131">                                !    PV_ADV_UPWIND1  - upwind, first order</span>
<span id="L1132"></span>
<span id="L1133">! === module MOM_PressureForce ===</span>
<span id="L1134">ANALYTIC_FV_PGF = True          !   [Boolean] default = True</span>
<span id="L1135">                                ! If true the pressure gradient forces are calculated with a finite volume form</span>
<span id="L1136">                                ! that analytically integrates the equations of state in pressure to avoid any</span>
<span id="L1137">                                ! possibility of numerical thermobaric instability, as described in Adcroft et</span>
<span id="L1138">                                ! al., O. Mod. (2008).</span>
<span id="L1139"></span>
<span id="L1140">! === module MOM_PressureForce_FV ===</span>
<span id="L1141">RHO_PGF_REF = 1035.0            !   [kg m-3] default = 1035.0</span>
<span id="L1142">                                ! The reference density that is subtracted off when calculating pressure</span>
<span id="L1143">                                ! gradient forces.  Its inverse is subtracted off of specific volumes when in</span>
<span id="L1144">                                ! non-Boussinesq mode.  The default is RHO_0.</span>
<span id="L1145">RHO_PGF_REF_BUG = True          !   [Boolean] default = True</span>
<span id="L1146">                                ! If true, recover a bug that RHO_0 (the mean seawater density in Boussinesq</span>
<span id="L1147">                                ! mode) and RHO_PGF_REF (the subtracted reference density in finite volume</span>
<span id="L1148">                                ! pressure gradient forces) are incorrectly interchanged in several instances in</span>
<span id="L1149">                                ! Boussinesq mode.</span>
<span id="L1150">SSH_IN_EOS_PRESSURE_FOR_PGF = False !   [Boolean] default = False</span>
<span id="L1151">                                ! If true, include contributions from the sea surface height in the height-based</span>
<span id="L1152">                                ! pressure used in the equation of state calculations for the Boussinesq</span>
<span id="L1153">                                ! pressure gradient forces, including adjustments for atmospheric or sea-ice</span>
<span id="L1154">                                ! pressure.</span>
<span id="L1155">MASS_WEIGHT_IN_PRESSURE_GRADIENT = False !   [Boolean] default = False</span>
<span id="L1156">                                ! If true, use mass weighting when interpolating T/S for integrals near the</span>
<span id="L1157">                                ! bathymetry in FV pressure gradient calculations.</span>
<span id="L1158">MASS_WEIGHT_IN_PRESSURE_GRADIENT_TOP = False !   [Boolean] default = False</span>
<span id="L1159">                                ! If true and MASS_WEIGHT_IN_PRESSURE_GRADIENT is true, use mass weighting when</span>
<span id="L1160">                                ! interpolating T/S for integrals near the top of the water column in FV</span>
<span id="L1161">                                ! pressure gradient calculations.</span>
<span id="L1162">MASS_WEIGHT_IN_PGF_VANISHED_ONLY = False !   [Boolean] default = False</span>
<span id="L1163">                                ! If true, use mass weighting when interpolating T/S for integrals only if one</span>
<span id="L1164">                                ! side is vanished according to RESET_INTXPA_H_NONVANISHED.</span>
<span id="L1165">CORRECTION_INTXPA = False       !   [Boolean] default = False</span>
<span id="L1166">                                ! If true, use a correction for surface pressure curvature in intx_pa.</span>
<span id="L1167">RESET_INTXPA_INTEGRAL = False   !   [Boolean] default = False</span>
<span id="L1168">                                ! If true, reset INTXPA to match pressures at first nonvanished cell. Includes</span>
<span id="L1169">                                ! pressure correction.</span>
<span id="L1170">RESET_INTXPA_INTEGRAL_FLATTEST = False !   [Boolean] default = False</span>
<span id="L1171">                                ! If true, use flattest interface as reference interface where there is no</span>
<span id="L1172">                                ! better choice for RESET_INTXPA_INTEGRAL. Otherwise, use surface interface.</span>
<span id="L1173">USE_INACCURATE_PGF_RHO_ANOM = False !   [Boolean] default = False</span>
<span id="L1174">                                ! If true, use a form of the PGF that uses the reference density in an</span>
<span id="L1175">                                ! inaccurate way. This is not recommended.</span>
<span id="L1176">RECONSTRUCT_FOR_PRESSURE = True !   [Boolean] default = True</span>
<span id="L1177">                                ! If True, use vertical reconstruction of T &amp; S within the integrals of the FV</span>
<span id="L1178">                                ! pressure gradient calculation. If False, use the constant-by-layer algorithm.</span>
<span id="L1179">                                ! The default is set by USE_REGRIDDING.</span>
<span id="L1180">PRESSURE_RECONSTRUCTION_SCHEME = 1 ! default = 1</span>
<span id="L1181">                                ! Order of vertical reconstruction of T/S to use in the integrals within the FV</span>
<span id="L1182">                                ! pressure gradient calculation.</span>
<span id="L1183">                                !  0: PCM or no reconstruction.</span>
<span id="L1184">                                !  1: PLM reconstruction.</span>
<span id="L1185">                                !  2: PPM reconstruction.</span>
<span id="L1186">                                !  3: PLM with least squares slope.</span>
<span id="L1187">BOUNDARY_EXTRAPOLATION_PRESSURE = True !   [Boolean] default = True</span>
<span id="L1188">                                ! If true, the reconstruction of T &amp; S for pressure in boundary cells is</span>
<span id="L1189">                                ! extrapolated, rather than using PCM in these cells. If true, the same order</span>
<span id="L1190">                                ! polynomial is used as is used for the interior cells.</span>
<span id="L1191">USE_STANLEY_PGF = False         !   [Boolean] default = False</span>
<span id="L1192">                                ! If true, turn on Stanley SGS T variance parameterization in PGF code.</span>
<span id="L1193"></span>
<span id="L1194">! === module MOM_Zanna_Bolton ===</span>
<span id="L1195">USE_ZB2020 = False              !   [Boolean] default = False</span>
<span id="L1196">                                ! If true, turns on Zanna-Bolton-2020 (ZB) subgrid momentum parameterization of</span>
<span id="L1197">                                ! mesoscale eddies.</span>
<span id="L1198"></span>
<span id="L1199">! === module MOM_hor_visc ===</span>
<span id="L1200">USE_CIRCULATION_IN_HORVISC = False !   [Boolean] default = False</span>
<span id="L1201">                                ! Use circulation theorem to compute vorticity in horvisc module (for ZB20 or</span>
<span id="L1202">                                ! Leith)</span>
<span id="L1203">USE_CONT_THICKNESS = False      !   [Boolean] default = False</span>
<span id="L1204">                                ! If true, use thickness at velocity points from continuity solver. This option</span>
<span id="L1205">                                ! currently only works with split mode.</span>
<span id="L1206">LAPLACIAN = True                !   [Boolean] default = False</span>
<span id="L1207">                                ! If true, use a Laplacian horizontal viscosity.</span>
<span id="L1208">KH = 0.0                        !   [m2 s-1] default = 0.0</span>
<span id="L1209">                                ! The background Laplacian horizontal viscosity.</span>
<span id="L1210">KH_BG_MIN = 0.0                 !   [m2 s-1] default = 0.0</span>
<span id="L1211">                                ! The minimum value allowed for Laplacian horizontal viscosity, KH.</span>
<span id="L1212">KH_VEL_SCALE = 0.0              !   [m s-1] default = 0.0</span>
<span id="L1213">                                ! The velocity scale which is multiplied by the grid spacing to calculate the</span>
<span id="L1214">                                ! Laplacian viscosity. The final viscosity is the largest of this scaled</span>
<span id="L1215">                                ! viscosity, the Smagorinsky and Leith viscosities, and KH.</span>
<span id="L1216">KH_SIN_LAT = 0.0                !   [m2 s-1] default = 0.0</span>
<span id="L1217">                                ! The amplitude of a latitudinally-dependent background viscosity of the form</span>
<span id="L1218">                                ! KH_SIN_LAT*(SIN(LAT)**KH_PWR_OF_SINE).</span>
<span id="L1219">SMAGORINSKY_KH = False          !   [Boolean] default = False</span>
<span id="L1220">                                ! If true, use a Smagorinsky nonlinear eddy viscosity.</span>
<span id="L1221">LEITH_KH = False                !   [Boolean] default = False</span>
<span id="L1222">                                ! If true, use a Leith nonlinear eddy viscosity.</span>
<span id="L1223">BOUND_KH = True                 !   [Boolean] default = True</span>
<span id="L1224">                                ! If true, the Laplacian coefficient is locally limited to be stable.</span>
<span id="L1225">EY24_EBT_BS = False             !   [Boolean] default = False</span>
<span id="L1226">                                ! If true, use the backscatter scheme (EBT mode with kill switch) developed by</span>
<span id="L1227">                                ! Yankovsky et al. (2024).</span>
<span id="L1228">ANISOTROPIC_VISCOSITY = False   !   [Boolean] default = False</span>
<span id="L1229">                                ! If true, allow anistropic viscosity in the Laplacian horizontal viscosity.</span>
<span id="L1230">ADD_LES_VISCOSITY = False       !   [Boolean] default = False</span>
<span id="L1231">                                ! If true, adds the viscosity from Smagorinsky and Leith to the background</span>
<span id="L1232">                                ! viscosity instead of taking the maximum.</span>
<span id="L1233">BIHARMONIC = True               !   [Boolean] default = True</span>
<span id="L1234">                                ! If true, use a biharmonic horizontal viscosity. BIHARMONIC may be used with</span>
<span id="L1235">                                ! LAPLACIAN.</span>
<span id="L1236">AH = 0.0                        !   [m4 s-1] default = 0.0</span>
<span id="L1237">                                ! The background biharmonic horizontal viscosity.</span>
<span id="L1238">AH_VEL_SCALE = 0.01             !   [m s-1] default = 0.0</span>
<span id="L1239">                                ! The velocity scale which is multiplied by the cube of the grid spacing to</span>
<span id="L1240">                                ! calculate the biharmonic viscosity. The final viscosity is the largest of this</span>
<span id="L1241">                                ! scaled viscosity, the Smagorinsky and Leith viscosities, and AH.</span>
<span id="L1242">AH_TIME_SCALE = 0.0             !   [s] default = 0.0</span>
<span id="L1243">                                ! A time scale whose inverse is multiplied by the fourth power of the grid</span>
<span id="L1244">                                ! spacing to calculate biharmonic viscosity. The final viscosity is the largest</span>
<span id="L1245">                                ! of all viscosity formulations in use. 0.0 means that it&#x27;s not used.</span>
<span id="L1246">SMAGORINSKY_AH = True           !   [Boolean] default = False</span>
<span id="L1247">                                ! If true, use a biharmonic Smagorinsky nonlinear eddy viscosity.</span>
<span id="L1248">LEITH_AH = False                !   [Boolean] default = False</span>
<span id="L1249">                                ! If true, use a biharmonic Leith nonlinear eddy viscosity.</span>
<span id="L1250">USE_LEITHY = False              !   [Boolean] default = False</span>
<span id="L1251">                                ! If true, use a biharmonic Leith nonlinear eddy viscosity together with a</span>
<span id="L1252">                                ! harmonic backscatter.</span>
<span id="L1253">BOUND_AH = True                 !   [Boolean] default = True</span>
<span id="L1254">                                ! If true, the biharmonic coefficient is locally limited to be stable.</span>
<span id="L1255">RE_AH = 0.0                     !   [nondim] default = 0.0</span>
<span id="L1256">                                ! If nonzero, the biharmonic coefficient is scaled so that the biharmonic</span>
<span id="L1257">                                ! Reynolds number is equal to this.</span>
<span id="L1258">BACKSCATTER_UNDERBOUND = True   !   [Boolean] default = False</span>
<span id="L1259">                                ! If true, the bounds on the biharmonic viscosity are allowed to increase where</span>
<span id="L1260">                                ! the Laplacian viscosity is negative (due to backscatter parameterizations)</span>
<span id="L1261">                                ! beyond the largest timestep-dependent stable values of biharmonic viscosity</span>
<span id="L1262">                                ! when no Laplacian viscosity is applied.  The default is true for historical</span>
<span id="L1263">                                ! reasons, but this option probably should not be used because it can contribute</span>
<span id="L1264">                                ! to numerical instabilities.</span>
<span id="L1265">SMAG_BI_CONST = 0.06            !   [nondim] default = 0.0</span>
<span id="L1266">                                ! The nondimensional biharmonic Smagorinsky constant, typically 0.015 - 0.06.</span>
<span id="L1267">BOUND_CORIOLIS_BIHARM = False   !   [Boolean] default = False</span>
<span id="L1268">                                ! If true use a viscosity that increases with the square of the velocity shears,</span>
<span id="L1269">                                ! so that the resulting viscous drag is of comparable magnitude to the Coriolis</span>
<span id="L1270">                                ! terms when the velocity differences between adjacent grid points is</span>
<span id="L1271">                                ! 0.5*BOUND_CORIOLIS_VEL.  The default is the value of BOUND_CORIOLIS (or</span>
<span id="L1272">                                ! false).</span>
<span id="L1273">USE_LAND_MASK_FOR_HVISC = True  !   [Boolean] default = True</span>
<span id="L1274">                                ! If true, use the land mask for the computation of thicknesses at velocity</span>
<span id="L1275">                                ! locations. This eliminates the dependence on arbitrary values over land or</span>
<span id="L1276">                                ! outside of the domain.</span>
<span id="L1277">HORVISC_BOUND_COEF = 0.8        !   [nondim] default = 0.8</span>
<span id="L1278">                                ! The nondimensional coefficient of the ratio of the viscosity bounds to the</span>
<span id="L1279">                                ! theoretical maximum for stability without considering other terms.</span>
<span id="L1280">USE_KH_BG_2D = False            !   [Boolean] default = False</span>
<span id="L1281">                                ! If true, read a file containing 2-d background harmonic viscosities. The final</span>
<span id="L1282">                                ! viscosity is the maximum of the other terms and this background value.</span>
<span id="L1283">FRICTWORK_BUG = False           !   [Boolean] default = False</span>
<span id="L1284">                                ! If true, retain an answer-changing bug in calculating the FrictWork, which</span>
<span id="L1285">                                ! cancels the h in thickness flux and the h at velocity point. This is not</span>
<span id="L1286">                                ! recommended.</span>
<span id="L1287">OBC_SPECIFIED_STRAIN_BUG = True !   [Boolean] default = True</span>
<span id="L1288">                                ! If true, recover a bug that specified shear strain option at open boundaries</span>
<span id="L1289">                                ! cannot be applied.</span>
<span id="L1290"></span>
<span id="L1291">! === module MOM_vert_friction ===</span>
<span id="L1292">VERT_FRICTION_ANSWER_DATE = 99991231 ! default = 99991231</span>
<span id="L1293">                                ! The vintage of the order of arithmetic and expressions in the viscous</span>
<span id="L1294">                                ! calculations.  Values below 20190101 recover the answers from the end of 2018,</span>
<span id="L1295">                                ! while higher values use expressions that do not use an arbitrary hard-coded</span>
<span id="L1296">                                ! maximum viscous coupling coefficient between layers.  Values below 20230601</span>
<span id="L1297">                                ! recover a form of the viscosity within the mixed layer that breaks up the</span>
<span id="L1298">                                ! magnitude of the wind stress in some non-Boussinesq cases.</span>
<span id="L1299">DIRECT_STRESS = False           !   [Boolean] default = False</span>
<span id="L1300">                                ! If true, the wind stress is distributed over the topmost HMIX_STRESS of fluid</span>
<span id="L1301">                                ! (like in HYCOM), and an added mixed layer viscosity or a physically based</span>
<span id="L1302">                                ! boundary layer turbulence parameterization is not needed for stability.</span>
<span id="L1303">FIXED_DEPTH_LOTW_ML = False     !   [Boolean] default = False</span>
<span id="L1304">                                ! If true, use a Law-of-the-wall prescription for the mixed layer viscosity</span>
<span id="L1305">                                ! within a boundary layer that is the lesser of HMIX_FIXED and the total depth</span>
<span id="L1306">                                ! of the ocean in a column.</span>
<span id="L1307">LOTW_VISCOUS_ML_FLOOR = False   !   [Boolean] default = False</span>
<span id="L1308">                                ! If true, use a Law-of-the-wall prescription to set a lower bound on the</span>
<span id="L1309">                                ! viscous coupling between layers within the surface boundary layer, based the</span>
<span id="L1310">                                ! distance of interfaces from the surface.  This only acts when there are large</span>
<span id="L1311">                                ! changes in the thicknesses of successive layers or when the viscosity is set</span>
<span id="L1312">                                ! externally and the wind stress has subsequently increased.</span>
<span id="L1313">VON_KARMAN_CONST = 0.41         !   [nondim] default = 0.41</span>
<span id="L1314">                                ! The value the von Karman constant as used for mixed layer viscosity.</span>
<span id="L1315">HARMONIC_VISC = False           !   [Boolean] default = False</span>
<span id="L1316">                                ! If true, use the harmonic mean thicknesses for calculating the vertical</span>
<span id="L1317">                                ! viscosity.</span>
<span id="L1318">HARMONIC_BL_SCALE = 0.0         !   [nondim] default = 0.0</span>
<span id="L1319">                                ! A scale to determine when water is in the boundary layers based solely on</span>
<span id="L1320">                                ! harmonic mean thicknesses for the purpose of determining the extent to which</span>
<span id="L1321">                                ! the thicknesses used in the viscosities are upwinded.</span>
<span id="L1322">HMIX_FIXED = 0.01               !   [m]</span>
<span id="L1323">                                ! The prescribed depth over which the near-surface viscosity and diffusivity are</span>
<span id="L1324">                                ! elevated when the bulk mixed layer is not used.</span>
<span id="L1325">USE_GL90_IN_SSW = False         !   [Boolean] default = False</span>
<span id="L1326">                                ! If true, use simpler method to calculate 1/N^2 in GL90 vertical viscosity</span>
<span id="L1327">                                ! coefficient. This method is valid in stacked shallow water mode.</span>
<span id="L1328">KV_ML_INVZ2 = 0.0               !   [m2 s-1] default = 0.0</span>
<span id="L1329">                                ! An extra kinematic viscosity in a mixed layer of thickness HMIX_FIXED, with</span>
<span id="L1330">                                ! the actual viscosity scaling as 1/(z*HMIX_FIXED)^2, where z is the distance</span>
<span id="L1331">                                ! from the surface, to allow for finite wind stresses to be transmitted through</span>
<span id="L1332">                                ! infinitesimally thin surface layers.  This is an older option for numerical</span>
<span id="L1333">                                ! convenience without a strong physical basis, and its use is now discouraged.</span>
<span id="L1334">CFL_TRUNCATE = 0.5              !   [nondim] default = 0.5</span>
<span id="L1335">                                ! The value of the CFL number that will cause velocity components to be</span>
<span id="L1336">                                ! truncated; instability can occur past 0.5.</span>
<span id="L1337">CFL_REPORT_FOLLOW = False       !   [Boolean] default = False</span>
<span id="L1338">                                ! Whether the reporting CFL should follow the current value of the truncation</span>
<span id="L1339">                                ! CFL (which may change if the truncation value is ramping over time).</span>
<span id="L1340">CFL_REPORT = 0.5                !   [nondim] default = 0.5</span>
<span id="L1341">                                ! The value of the CFL number that causes accelerations to be reported; the</span>
<span id="L1342">                                ! default is CFL_TRUNCATE.</span>
<span id="L1343">CFL_TRUNCATE_RAMP_TIME = 0.0    !   [s] default = 0.0</span>
<span id="L1344">                                ! The time over which the CFL truncation value is ramped up at the beginning of</span>
<span id="L1345">                                ! the run.</span>
<span id="L1346">CFL_TRUNCATE_START = 0.0        !   [nondim] default = 0.0</span>
<span id="L1347">                                ! The start value of the truncation CFL number used when ramping up CFL_TRUNC.</span>
<span id="L1348">STOKES_MIXING_COMBINED = False  !   [Boolean] default = False</span>
<span id="L1349">                                ! Flag to use Stokes drift Mixing via the Lagrangian  current (Eulerian plus</span>
<span id="L1350">                                ! Stokes drift).  Still needs work and testing, so not recommended for use.</span>
<span id="L1351">VEL_UNDERFLOW = 0.0             !   [m s-1] default = 0.0</span>
<span id="L1352">                                ! A negligibly small velocity magnitude below which velocity components are set</span>
<span id="L1353">                                ! to 0.  A reasonable value might be 1e-30 m/s, which is less than an Angstrom</span>
<span id="L1354">                                ! divided by the age of the universe.</span>
<span id="L1355"></span>
<span id="L1356">! === module MOM_barotropic ===</span>
<span id="L1357">USE_BT_CONT_TYPE = True         !   [Boolean] default = True</span>
<span id="L1358">                                ! If true, use a structure with elements that describe effective face areas from</span>
<span id="L1359">                                ! the summed continuity solver as a function the barotropic flow in coupling</span>
<span id="L1360">                                ! between the barotropic and baroclinic flow.  This is only used if SPLIT is</span>
<span id="L1361">                                ! true.</span>
<span id="L1362">INTEGRAL_BT_CONTINUITY = False  !   [Boolean] default = False</span>
<span id="L1363">                                ! If true, use the time-integrated velocity over the barotropic steps to</span>
<span id="L1364">                                ! determine the integrated transports used to update the continuity equation.</span>
<span id="L1365">                                ! Otherwise the transports are the sum of the transports based on a series of</span>
<span id="L1366">                                ! instantaneous velocities and the BT_CONT_TYPE for transports.  This is only</span>
<span id="L1367">                                ! valid if USE_BT_CONT_TYPE = True.</span>
<span id="L1368">BOUND_BT_CORRECTION = False     !   [Boolean] default = False</span>
<span id="L1369">                                ! If true, the corrective pseudo mass-fluxes into the barotropic solver are</span>
<span id="L1370">                                ! limited to values that require less than maxCFL_BT_cont to be accommodated.</span>
<span id="L1371">ADJUST_BT_CONT = False          !   [Boolean] default = False</span>
<span id="L1372">                                ! If true, adjust the curve fit to the BT_cont type that is used by the</span>
<span id="L1373">                                ! barotropic solver to match the transport about which the flow is being</span>
<span id="L1374">                                ! linearized.</span>
<span id="L1375">GRADUAL_BT_ICS = False          !   [Boolean] default = False</span>
<span id="L1376">                                ! If true, adjust the initial conditions for the barotropic solver to the values</span>
<span id="L1377">                                ! from the layered solution over a whole timestep instead of instantly. This is</span>
<span id="L1378">                                ! a decent approximation to the inclusion of sum(u dh_dt) while also correcting</span>
<span id="L1379">                                ! for truncation errors.</span>
<span id="L1380">BT_USE_VISC_REM_U_UH0 = False   !   [Boolean] default = False</span>
<span id="L1381">                                ! If true, use the viscous remnants when estimating the barotropic velocities</span>
<span id="L1382">                                ! that were used to calculate uh0 and vh0.  False is probably the better choice.</span>
<span id="L1383">BT_PROJECT_VELOCITY = False     !   [Boolean] default = False</span>
<span id="L1384">                                ! If true, step the barotropic velocity first and project out the velocity</span>
<span id="L1385">                                ! tendency by 1+BEBT when calculating the transport.  The default (false) is to</span>
<span id="L1386">                                ! use a predictor continuity step to find the pressure field, and then to do a</span>
<span id="L1387">                                ! corrector continuity step using a weighted average of the old and new</span>
<span id="L1388">                                ! velocities, with weights of (1-BEBT) and BEBT.</span>
<span id="L1389">BT_NONLIN_STRESS = False        !   [Boolean] default = False</span>
<span id="L1390">                                ! If true, use the full depth of the ocean at the start of the barotropic step</span>
<span id="L1391">                                ! when calculating the surface stress contribution to the barotropic</span>
<span id="L1392">                                ! acclerations.  Otherwise use the depth based on bathyT.</span>
<span id="L1393">DYNAMIC_SURFACE_PRESSURE = False !   [Boolean] default = False</span>
<span id="L1394">                                ! If true, add a dynamic pressure due to a viscous ice shelf, for instance.</span>
<span id="L1395">BT_CORIOLIS_SCALE = 1.0         !   [nondim] default = 1.0</span>
<span id="L1396">                                ! A factor by which the barotropic Coriolis anomaly terms are scaled.</span>
<span id="L1397">BAROTROPIC_ANSWER_DATE = 99991231 ! default = 99991231</span>
<span id="L1398">                                ! The vintage of the expressions in the barotropic solver. Values below 20190101</span>
<span id="L1399">                                ! recover the answers from the end of 2018, while higher values use more</span>
<span id="L1400">                                ! efficient or general expressions.</span>
<span id="L1401">VISC_REM_BT_WEIGHT_BUG = False  !   [Boolean] default = False</span>
<span id="L1402">                                ! If true, recover a bug in barotropic solver that uses an unnormalized weight</span>
<span id="L1403">                                ! function for vertical averages of baroclinic velocity and forcing. Default of</span>
<span id="L1404">                                ! this flag is set by VISC_REM_BUG.</span>
<span id="L1405">DTBT_RESTART_BUG = True         !   [Boolean] default = True</span>
<span id="L1406">                                ! If true, recover a bug where the barotropic timestep DTBT read from a restart</span>
<span id="L1407">                                ! file is immediately overridden by a recalculation on the first dynamics step.</span>
<span id="L1408">TIDAL_SAL_FLATHER = False       !   [Boolean] default = False</span>
<span id="L1409">                                ! If true, then apply adjustments to the external gravity wave speed used with</span>
<span id="L1410">                                ! the Flather OBC routine consistent with the barotropic solver. This applies to</span>
<span id="L1411">                                ! cases with  tidal forcing using the scalar self-attraction approximation. The</span>
<span id="L1412">                                ! default is currently False in order to retain previous answers but should be</span>
<span id="L1413">                                ! set to True for new experiments</span>
<span id="L1414">SADOURNY = True                 !   [Boolean] default = True</span>
<span id="L1415">                                ! If true, the Coriolis terms are discretized with the Sadourny (1975) energy</span>
<span id="L1416">                                ! conserving scheme, otherwise the Arakawa &amp; Hsu scheme is used.  If the</span>
<span id="L1417">                                ! internal deformation radius is not resolved, the Sadourny scheme should</span>
<span id="L1418">                                ! probably be used.</span>
<span id="L1419">BT_THICK_SCHEME = &quot;FROM_BT_CONT&quot; ! default = &quot;FROM_BT_CONT&quot;</span>
<span id="L1420">                                ! A string describing the scheme that is used to set the open face areas used</span>
<span id="L1421">                                ! for barotropic transport and the relative weights of the accelerations. Valid</span>
<span id="L1422">                                ! values are:</span>
<span id="L1423">                                !    ARITHMETIC - arithmetic mean layer thicknesses</span>
<span id="L1424">                                !    HARMONIC - harmonic mean layer thicknesses</span>
<span id="L1425">                                !    HYBRID (the default) - use arithmetic means for</span>
<span id="L1426">                                !       layers above the shallowest bottom, the harmonic</span>
<span id="L1427">                                !       mean for layers below, and a weighted average for</span>
<span id="L1428">                                !       layers that straddle that depth</span>
<span id="L1429">                                !    FROM_BT_CONT - use the average thicknesses kept</span>
<span id="L1430">                                !       in the h_u and h_v fields of the BT_cont_type</span>
<span id="L1431">BT_STRONG_DRAG = False          !   [Boolean] default = False</span>
<span id="L1432">                                ! If true, use a stronger estimate of the retarding effects of strong bottom</span>
<span id="L1433">                                ! drag, by making it implicit with the barotropic time-step instead of implicit</span>
<span id="L1434">                                ! with the baroclinic time-step and dividing by the number of barotropic steps.</span>
<span id="L1435">BT_LINEAR_WAVE_DRAG = False     !   [Boolean] default = False</span>
<span id="L1436">                                ! If true, apply a linear drag to the barotropic velocities, using rates set by</span>
<span id="L1437">                                ! lin_drag_u &amp; _v divided by the depth of the ocean.  This was introduced to</span>
<span id="L1438">                                ! facilitate tide modeling.</span>
<span id="L1439">BT_LINEAR_FREQ_DRAG = False     !   [Boolean] default = False</span>
<span id="L1440">                                ! If true, apply frequency-dependent drag to the tidal velocities. The streaming</span>
<span id="L1441">                                ! band-pass filter must be turned on.</span>
<span id="L1442">CLIP_BT_VELOCITY = False        !   [Boolean] default = False</span>
<span id="L1443">                                ! If true, limit any velocity components that exceed CFL_TRUNCATE.  This should</span>
<span id="L1444">                                ! only be used as a desperate debugging measure.</span>
<span id="L1445">MAXCFL_BT_CONT = 0.25           !   [nondim] default = 0.25</span>
<span id="L1446">                                ! The maximum permitted CFL number associated with the barotropic accelerations</span>
<span id="L1447">                                ! from the summed velocities times the time-derivatives of thicknesses.</span>
<span id="L1448">DT_BT_FILTER = -0.25            !   [sec or nondim] default = -0.25</span>
<span id="L1449">                                ! A time-scale over which the barotropic mode solutions are filtered, in seconds</span>
<span id="L1450">                                ! if positive, or as a fraction of DT if negative. When used this can never be</span>
<span id="L1451">                                ! taken to be longer than 2*dt.  Set this to 0 to apply no filtering.</span>
<span id="L1452">G_BT_EXTRA = 0.0                !   [nondim] default = 0.0</span>
<span id="L1453">                                ! A nondimensional factor by which gtot is enhanced.</span>
<span id="L1454">SSH_EXTRA = 10.0                !   [m] default = 10.0</span>
<span id="L1455">                                ! An estimate of how much higher SSH might get, for use in calculating the safe</span>
<span id="L1456">                                ! external wave speed. The default is the minimum of 10 m or 5% of</span>
<span id="L1457">                                ! MAXIMUM_DEPTH.</span>
<span id="L1458">LINEARIZED_BT_CORIOLIS = True   !   [Boolean] default = True</span>
<span id="L1459">                                ! If true use the bottom depth instead of the total water column thickness in</span>
<span id="L1460">                                ! the barotropic Coriolis term calculations.</span>
<span id="L1461">BEBT = 0.1                      !   [nondim] default = 0.1</span>
<span id="L1462">                                ! BEBT determines whether the barotropic time stepping uses the forward-backward</span>
<span id="L1463">                                ! time-stepping scheme or a backward Euler scheme. BEBT is valid in the range</span>
<span id="L1464">                                ! from 0 (for a forward-backward treatment of nonrotating gravity waves) to 1</span>
<span id="L1465">                                ! (for a backward Euler treatment). In practice, BEBT must be greater than about</span>
<span id="L1466">                                ! 0.05.</span>
<span id="L1467">DTBT = 30.0                     !   [s or nondim] default = -0.98</span>
<span id="L1468">                                ! The barotropic time step, in s. DTBT is only used with the split explicit time</span>
<span id="L1469">                                ! stepping. To set the time step automatically based the maximum stable value</span>
<span id="L1470">                                ! use 0, or a negative value gives the fraction of the stable value. Setting</span>
<span id="L1471">                                ! DTBT to 0 is the same as setting it to -0.98. The value of DTBT that will</span>
<span id="L1472">                                ! actually be used is an integer fraction of DT, rounding down.</span>
<span id="L1473">BT_USE_OLD_CORIOLIS_BRACKET_BUG = False !   [Boolean] default = False</span>
<span id="L1474">                                ! If True, use an order of operations that is not bitwise rotationally symmetric</span>
<span id="L1475">                                ! in the meridional Coriolis term of the barotropic solver.</span>
<span id="L1476">MASK_COASTAL_PRESSURE_FORCE = False !   [Boolean] default = False</span>
<span id="L1477">                                ! If true, use the land masks to zero out the diagnosed barotropic pressure</span>
<span id="L1478">                                ! gradient accelerations at coastal or land points.  This changes diagnostics</span>
<span id="L1479">                                ! and improves the reproducibility of certain debugging checksums, but it does</span>
<span id="L1480">                                ! not alter the solutions themselves.</span>
<span id="L1481"></span>
<span id="L1482">! === module MOM_mixed_layer_restrat ===</span>
<span id="L1483">MIXEDLAYER_RESTRAT = False      !   [Boolean] default = False</span>
<span id="L1484">                                ! If true, a density-gradient dependent re-stratifying flow is imposed in the</span>
<span id="L1485">                                ! mixed layer. Can be used in ALE mode without restriction but in layer mode can</span>
<span id="L1486">                                ! only be used if BULKMIXEDLAYER is true.</span>
<span id="L1487"></span>
<span id="L1488">! === module MOM_diagnostics ===</span>
<span id="L1489">DIAG_EBT_MONO_N2_COLUMN_FRACTION = 0.0 !   [nondim] default = 0.0</span>
<span id="L1490">                                ! The lower fraction of water column over which N2 is limited as monotonic for</span>
<span id="L1491">                                ! the purposes of calculating the equivalent barotropic wave speed.</span>
<span id="L1492">DIAG_EBT_MONO_N2_DEPTH = -1.0   !   [m] default = -1.0</span>
<span id="L1493">                                ! The depth below which N2 is limited as monotonic for the purposes of</span>
<span id="L1494">                                ! calculating the equivalent barotropic wave speed.</span>
<span id="L1495">INTERNAL_WAVE_SPEED_TOL = 0.001 !   [nondim] default = 0.001</span>
<span id="L1496">                                ! The fractional tolerance for finding the wave speeds.</span>
<span id="L1497">INTERNAL_WAVE_SPEED_MIN = 0.0   !   [m s-1] default = 0.0</span>
<span id="L1498">                                ! A floor in the first mode speed below which 0 used instead.</span>
<span id="L1499">INTERNAL_WAVE_SPEED_BETTER_EST = True !   [Boolean] default = True</span>
<span id="L1500">                                ! If true, use a more robust estimate of the first mode wave speed as the</span>
<span id="L1501">                                ! starting point for iterations.</span>
<span id="L1502">INTWAVE_REMAPPING_USE_OM4_SUBCELLS = True !   [Boolean] default = True</span>
<span id="L1503">                                ! If true, use the OM4 remapping-via-subcells algorithm for calculating EBT</span>
<span id="L1504">                                ! structure. See REMAPPING_USE_OM4_SUBCELLS for details. We recommend setting</span>
<span id="L1505">                                ! this option to false.</span>
<span id="L1506"></span>
<span id="L1507">! === module MOM_diabatic_driver ===</span>
<span id="L1508">! The following parameters are used for diabatic processes.</span>
<span id="L1509">USE_LEGACY_DIABATIC_DRIVER = True !   [Boolean] default = True</span>
<span id="L1510">                                ! If true, use a legacy version of the diabatic subroutine. This is temporary</span>
<span id="L1511">                                ! and is needed to avoid change in answers.</span>
<span id="L1512">ENERGETICS_SFC_PBL = False      !   [Boolean] default = False</span>
<span id="L1513">                                ! If true, use an implied energetics planetary boundary layer scheme to</span>
<span id="L1514">                                ! determine the diffusivity and viscosity in the surface boundary layer.</span>
<span id="L1515">EPBL_IS_ADDITIVE = True         !   [Boolean] default = True</span>
<span id="L1516">                                ! If true, the diffusivity from ePBL is added to all other diffusivities.</span>
<span id="L1517">                                ! Otherwise, the larger of kappa-shear and ePBL diffusivities are used.</span>
<span id="L1518">INTERNAL_TIDES = False          !   [Boolean] default = False</span>
<span id="L1519">                                ! If true, use the code that advances a separate set of equations for the</span>
<span id="L1520">                                ! internal tide energy density.</span>
<span id="L1521">MASSLESS_MATCH_TARGETS = True   !   [Boolean] default = True</span>
<span id="L1522">                                ! If true, the temperature and salinity of massless layers are kept consistent</span>
<span id="L1523">                                ! with their target densities. Otherwise the properties of massless layers</span>
<span id="L1524">                                ! evolve diffusively to match massive neighboring layers.</span>
<span id="L1525">AGGREGATE_FW_FORCING = True     !   [Boolean] default = True</span>
<span id="L1526">                                ! If true, the net incoming and outgoing fresh water fluxes are combined and</span>
<span id="L1527">                                ! applied as either incoming or outgoing depending on the sign of the net. If</span>
<span id="L1528">                                ! false, the net incoming fresh water flux is added to the model and thereafter</span>
<span id="L1529">                                ! the net outgoing is removed from the topmost non-vanished layers of the</span>
<span id="L1530">                                ! updated state. This does not apply to submarine melt (srunoff) which is</span>
<span id="L1531">                                ! handled separately.</span>
<span id="L1532">MIX_BOUNDARY_TRACERS = True     !   [Boolean] default = True</span>
<span id="L1533">                                ! If true, mix the passive tracers in massless layers at the bottom into the</span>
<span id="L1534">                                ! interior as though a diffusivity of KD_MIN_TR were operating.</span>
<span id="L1535">MIX_BOUNDARY_TRACER_ALE = False !   [Boolean] default = False</span>
<span id="L1536">                                ! If true and in ALE mode, mix the passive tracers in massless layers at the</span>
<span id="L1537">                                ! bottom into the interior as though a diffusivity of KD_MIN_TR were operating.</span>
<span id="L1538">KD_MIN_TR = 1.0E-08             !   [m2 s-1] default = 1.0E-08</span>
<span id="L1539">                                ! A minimal diffusivity that should always be applied to tracers, especially in</span>
<span id="L1540">                                ! massless layers near the bottom. The default is 0.1*KD.</span>
<span id="L1541">KD_BBL_TR = 0.0                 !   [m2 s-1] default = 0.0</span>
<span id="L1542">                                ! A bottom boundary layer tracer diffusivity that will allow for explicitly</span>
<span id="L1543">                                ! specified bottom fluxes. The entrainment at the bottom is at least</span>
<span id="L1544">                                ! sqrt(Kd_BBL_tr*dt) over the same distance.</span>
<span id="L1545">TRACER_TRIDIAG = False          !   [Boolean] default = False</span>
<span id="L1546">                                ! If true, use the passive tracer tridiagonal solver for T and S</span>
<span id="L1547">MINIMUM_FORCING_DEPTH = 0.001   !   [m] default = 0.001</span>
<span id="L1548">                                ! The smallest depth over which forcing can be applied. This only takes effect</span>
<span id="L1549">                                ! when near-surface layers become thin relative to this scale, in which case the</span>
<span id="L1550">                                ! forcing tendencies scaled down by distributing the forcing over this depth</span>
<span id="L1551">                                ! scale.</span>
<span id="L1552">EVAP_CFL_LIMIT = 0.8            !   [nondim] default = 0.8</span>
<span id="L1553">                                ! The largest fraction of a layer than can be lost to forcing (e.g. evaporation,</span>
<span id="L1554">                                ! sea-ice formation) in one time-step. The unused mass loss is passed down</span>
<span id="L1555">                                ! through the column.</span>
<span id="L1556">MLD_EN_VALS = 25.0, 2500.0, 2.5E+05 !   [J/m2] default = 25.0, 2500.0, 2.5E+05</span>
<span id="L1557">                                ! The energy values used to compute MLDs.  If not set (or all set to 0.), the</span>
<span id="L1558">                                ! default will overwrite to 25., 2500., 250000.</span>
<span id="L1559">BMLD_EN_VALS = 25.0, 2500.0, 2.5E+05 !   [J/m2] default = 25.0, 2500.0, 2.5E+05</span>
<span id="L1560">                                ! The energy values used to compute Bottom MLDs.  If not set (or all set to 0.),</span>
<span id="L1561">                                ! the default will overwrite to 25., 2500., 250000.</span>
<span id="L1562">DIAG_MLD_DENSITY_DIFF = 0.1     !   [kg/m3] default = 0.1</span>
<span id="L1563">                                ! The density difference used to determine a diagnostic mixed layer depth,</span>
<span id="L1564">                                ! MLD_user, following the definition of Levitus 1982. The MLD is the depth at</span>
<span id="L1565">                                ! which the density is larger than the surface density by the specified amount.</span>
<span id="L1566">DIAG_DEPTH_SUBML_N2 = 50.0      !   [m] default = 50.0</span>
<span id="L1567">                                ! The distance over which to calculate a diagnostic of the stratification at the</span>
<span id="L1568">                                ! base of the mixed layer.</span>
<span id="L1569"></span>
<span id="L1570">! === module MOM_CVMix_KPP ===</span>
<span id="L1571">! This is the MOM wrapper to CVMix:KPP</span>
<span id="L1572">! See http://cvmix.github.io/</span>
<span id="L1573">USE_KPP = True                  !   [Boolean] default = False</span>
<span id="L1574">                                ! If true, turns on the [CVMix] KPP scheme of Large et al., 1994, to calculate</span>
<span id="L1575">                                ! diffusivities and non-local transport in the OBL.</span>
<span id="L1576">KPP%</span>
<span id="L1577">PASSIVE = False                 !   [Boolean] default = False</span>
<span id="L1578">                                ! If True, puts KPP into a passive-diagnostic mode.</span>
<span id="L1579">APPLY_NONLOCAL_TRANSPORT = True !   [Boolean] default = True</span>
<span id="L1580">                                ! If True, applies the non-local transport to all tracers. If False, calculates</span>
<span id="L1581">                                ! the non-local transport and tendencies but purely for diagnostic purposes.</span>
<span id="L1582">N_SMOOTH = 0                    ! default = 0</span>
<span id="L1583">                                ! The number of times the 1-1-4-1-1 Laplacian filter is applied on OBL depth.</span>
<span id="L1584">RI_CRIT = 0.25                  !   [nondim] default = 0.3</span>
<span id="L1585">                                ! Critical bulk Richardson number used to define depth of the surface Ocean</span>
<span id="L1586">                                ! Boundary Layer (OBL).</span>
<span id="L1587">VON_KARMAN = 0.4                !   [nondim] default = 0.4</span>
<span id="L1588">                                ! von Karman constant.</span>
<span id="L1589">ENHANCE_DIFFUSION = True        !   [Boolean] default = True</span>
<span id="L1590">                                ! If True, adds enhanced diffusion at the based of the boundary layer.</span>
<span id="L1591">INTERP_TYPE = &quot;quadratic&quot;       ! default = &quot;quadratic&quot;</span>
<span id="L1592">                                ! Type of interpolation to determine the OBL depth.</span>
<span id="L1593">                                ! Allowed types are: linear, quadratic, cubic.</span>
<span id="L1594">INTERP_TYPE2 = &quot;LMD94&quot;          ! default = &quot;LMD94&quot;</span>
<span id="L1595">                                ! Type of interpolation to compute diff and visc at OBL_depth.</span>
<span id="L1596">                                ! Allowed types are: linear, quadratic, cubic or LMD94.</span>
<span id="L1597">STOKES_MOST = False             !   [Boolean] default = False</span>
<span id="L1598">                                ! If True, use Stokes Similarity package.</span>
<span id="L1599">COMPUTE_EKMAN = False           !   [Boolean] default = False</span>
<span id="L1600">                                ! If True, limit OBL depth to be no deeper than Ekman depth.</span>
<span id="L1601">COMPUTE_MONIN_OBUKHOV = False   !   [Boolean] default = False</span>
<span id="L1602">                                ! If True, limit the OBL depth to be no deeper than Monin-Obukhov depth.</span>
<span id="L1603">CS = 98.96                      !   [nondim] default = 98.96</span>
<span id="L1604">                                ! Parameter for computing velocity scale function.</span>
<span id="L1605">CS2 = 6.32739901508             !   [nondim] default = 6.32739901508</span>
<span id="L1606">                                ! Parameter for computing non-local term.</span>
<span id="L1607">DEEP_OBL_OFFSET = 0.0           !   [m] default = 0.0</span>
<span id="L1608">                                ! If non-zero, the distance above the bottom to which the OBL is clipped if it</span>
<span id="L1609">                                ! would otherwise reach the bottom. The smaller of this and 0.1D is used.</span>
<span id="L1610">FIXED_OBLDEPTH = False          !   [Boolean] default = False</span>
<span id="L1611">                                ! If True, fix the OBL depth to FIXED_OBLDEPTH_VALUE rather than using the OBL</span>
<span id="L1612">                                ! depth from CVMix. This option is just for testing purposes.</span>
<span id="L1613">FIXED_OBLDEPTH_VALUE = 30.0     !   [m] default = 30.0</span>
<span id="L1614">                                ! Value for the fixed OBL depth when fixedOBLdepth==True. This parameter is for</span>
<span id="L1615">                                ! just for testing purposes. It will over-ride the OBLdepth computed from CVMix.</span>
<span id="L1616">SURF_LAYER_EXTENT = 0.1         !   [nondim] default = 0.1</span>
<span id="L1617">                                ! Fraction of OBL depth considered in the surface layer.</span>
<span id="L1618">MINIMUM_OBL_DEPTH = 0.0         !   [m] default = 0.0</span>
<span id="L1619">                                ! If non-zero, a minimum depth to use for KPP OBL depth. Independent of this</span>
<span id="L1620">                                ! parameter, the OBL depth is always at least as deep as the first layer.</span>
<span id="L1621">MINIMUM_VT2 = 1.0E-10           !   [m2/s2] default = 1.0E-10</span>
<span id="L1622">                                ! Min of the unresolved velocity Vt2 used in Rib CVMix calculation.</span>
<span id="L1623">                                ! Scaling: MINIMUM_VT2 = const1*d*N*ws, with d=1m, N=1e-5/s, ws=1e-6 m/s.</span>
<span id="L1624">NLT_SHAPE = &quot;CVMix&quot;             ! default = &quot;CVMix&quot;</span>
<span id="L1625">                                ! MOM6 method to set nonlocal transport profile. Over-rides the result from</span>
<span id="L1626">                                ! CVMix.  Allowed values are:</span>
<span id="L1627">                                !    CVMix     - Uses the profiles from CVMix specified by MATCH_TECHNIQUE</span>
<span id="L1628">                                !    LINEAR    - A linear profile, 1-sigma</span>
<span id="L1629">                                !    PARABOLIC - A parabolic profile, (1-sigma)^2</span>
<span id="L1630">                                !    CUBIC     - A cubic profile, (1-sigma)^2(1+2*sigma)</span>
<span id="L1631">                                !    CUBIC_LMD - The original KPP profile</span>
<span id="L1632">MATCH_TECHNIQUE = &quot;SimpleShapes&quot; ! default = &quot;SimpleShapes&quot;</span>
<span id="L1633">                                ! CVMix method to set profile function for diffusivity and NLT, as well as</span>
<span id="L1634">                                ! matching across OBL base. Allowed values are:</span>
<span id="L1635">                                !    SimpleShapes      = sigma*(1-sigma)^2 for both diffusivity and NLT</span>
<span id="L1636">                                !    MatchGradient     = sigma*(1-sigma)^2 for NLT; diffusivity profile from</span>
<span id="L1637">                                !      matching</span>
<span id="L1638">                                !    MatchBoth         = match gradient for both diffusivity and NLT</span>
<span id="L1639">                                !    ParabolicNonLocal = sigma*(1-sigma)^2 for diffusivity; (1-sigma)^2 for NLT</span>
<span id="L1640">KPP_ZERO_DIFFUSIVITY = False    !   [Boolean] default = False</span>
<span id="L1641">                                ! If True, zeroes the KPP diffusivity and viscosity; for testing purpose.</span>
<span id="L1642">KPP_IS_ADDITIVE = True          !   [Boolean] default = True</span>
<span id="L1643">                                ! If true, adds KPP diffusivity to diffusivity from other schemes.</span>
<span id="L1644">                                ! If false, KPP is the only diffusivity wherever KPP is non-zero.</span>
<span id="L1645">KPP_SHORTWAVE_METHOD = &quot;MXL_SW&quot; ! default = &quot;MXL_SW&quot;</span>
<span id="L1646">                                ! Determines contribution of shortwave radiation to KPP surface buoyancy flux.</span>
<span id="L1647">                                ! Options include:</span>
<span id="L1648">                                !   ALL_SW: use total shortwave radiation</span>
<span id="L1649">                                !   MXL_SW: use shortwave radiation absorbed by mixing layer</span>
<span id="L1650">                                !   LV1_SW: use shortwave radiation absorbed by top model layer</span>
<span id="L1651">CVMix_ZERO_H_WORK_AROUND = 0.0  !   [m] default = 0.0</span>
<span id="L1652">                                ! A minimum thickness used to avoid division by small numbers in the vicinity of</span>
<span id="L1653">                                ! vanished layers. This is independent of MIN_THICKNESS used in other parts of</span>
<span id="L1654">                                ! MOM.</span>
<span id="L1655">USE_KPP_LT_K = False            !   [Boolean] default = False</span>
<span id="L1656">                                ! Flag for Langmuir turbulence enhancement of turbulent mixing coefficient.</span>
<span id="L1657">STOKES_MIXING = False           !   [Boolean] default = False</span>
<span id="L1658">                                ! Flag for Langmuir turbulence enhancement of turbulent mixing coefficient.</span>
<span id="L1659">USE_KPP_LT_VT2 = False          !   [Boolean] default = False</span>
<span id="L1660">                                ! Flag for Langmuir turbulence enhancement of Vt2 in Bulk Richardson Number.</span>
<span id="L1661">KPP_CVt2 = 1.6                  !   [nondim] default = 1.6</span>
<span id="L1662">                                ! Parameter for Stokes MOST convection entrainment (unresolved shear)</span>
<span id="L1663">KPP_ER_Cb = 0.96                !   [nondim] default = 0.96</span>
<span id="L1664">                                ! Entrainment Rule TKE buoyancy production weight</span>
<span id="L1665">KPP_ER_Cs = 0.038               !   [nondim] default = 0.038</span>
<span id="L1666">                                ! Entrainment Rule TKE Stokes production weight</span>
<span id="L1667">KPP_ER_Cu = 0.023               !   [nondim] default = 0.023</span>
<span id="L1668">                                ! Entrainment Rule TKE shear production weight</span>
<span id="L1669">KPP_OBL_DEPTH_BOUNDS_BUG = False !   [Boolean] default = False</span>
<span id="L1670">                                ! If true, limit the KPP boundary layer depth relative to the top of the</span>
<span id="L1671">                                ! bottommost layer instead of the seafloor.</span>
<span id="L1672">ANSWER_DATE = 20240101          ! default = 99991231</span>
<span id="L1673">                                ! The vintage of the order of arithmetic in the CVMix KPP calculations.  Values</span>
<span id="L1674">                                ! below 20240501 recover the answers from early in 2024, while higher values use</span>
<span id="L1675">                                ! expressions that have been refactored for rotational symmetry.  Values of</span>
<span id="L1676">                                ! 20260101 or higher replace some divisions with multiplication by reciprocals.</span>
<span id="L1677">%KPP</span>
<span id="L1678"></span>
<span id="L1679">! === module MOM_CVMix_conv ===</span>
<span id="L1680">! Parameterization of enhanced mixing due to convection via CVMix</span>
<span id="L1681">USE_CVMix_CONVECTION = False    !   [Boolean] default = False</span>
<span id="L1682">                                ! If true, turns on the enhanced mixing due to convection via CVMix. This scheme</span>
<span id="L1683">                                ! increases diapycnal diffs./viscs. at statically unstable interfaces. Relevant</span>
<span id="L1684">                                ! parameters are contained in the CVMix_CONVECTION% parameter block.</span>
<span id="L1685"></span>
<span id="L1686">! === module MOM_set_diffusivity ===</span>
<span id="L1687">FLUX_RI_MAX = 0.2               !   [nondim] default = 0.2</span>
<span id="L1688">                                ! The flux Richardson number where the stratification is large enough that N2 &gt;</span>
<span id="L1689">                                ! omega2.  The full expression for the Flux Richardson number is usually</span>
<span id="L1690">                                ! FLUX_RI_MAX*N2/(N2+OMEGA2).</span>
<span id="L1691">SET_DIFF_ANSWER_DATE = 99991231 ! default = 99991231</span>
<span id="L1692">                                ! The vintage of the order of arithmetic and expressions in the set diffusivity</span>
<span id="L1693">                                ! calculations.  Values below 20190101 recover the answers from the end of 2018,</span>
<span id="L1694">                                ! while higher values use updated and more robust forms of the same expressions.</span>
<span id="L1695">                                ! Values above 20250301 also use less confusing expressions to set the</span>
<span id="L1696">                                ! bottom-drag generated diffusivity when USE_LOTW_BBL_DIFFUSIVITY is false.</span>
<span id="L1697"></span>
<span id="L1698">! === module MOM_tidal_mixing ===</span>
<span id="L1699">! Vertical Tidal Mixing Parameterization</span>
<span id="L1700">USE_CVMix_TIDAL = False         !   [Boolean] default = False</span>
<span id="L1701">                                ! If true, turns on tidal mixing via CVMix</span>
<span id="L1702">INT_TIDE_DISSIPATION = False    !   [Boolean] default = False</span>
<span id="L1703">                                ! If true, use an internal tidal dissipation scheme to drive diapycnal mixing,</span>
<span id="L1704">                                ! along the lines of St. Laurent et al. (2002) and Simmons et al. (2004).</span>
<span id="L1705">ML_RADIATION = False            !   [Boolean] default = False</span>
<span id="L1706">                                ! If true, allow a fraction of TKE available from wind work to penetrate below</span>
<span id="L1707">                                ! the base of the mixed layer with a vertical decay scale determined by the</span>
<span id="L1708">                                ! minimum of: (1) The depth of the mixed layer, (2) an Ekman length scale.</span>
<span id="L1709">BBL_EFFIC = 0.2                 !   [nondim] default = 0.2</span>
<span id="L1710">                                ! The efficiency with which the energy extracted by bottom drag drives BBL</span>
<span id="L1711">                                ! diffusion.  This is only used if BOTTOMDRAGLAW is true.</span>
<span id="L1712">BBL_MIXING_MAX_DECAY = 200.0    !   [m] default = 200.0</span>
<span id="L1713">                                ! The maximum decay scale for the BBL diffusion, or 0 to allow the mixing to</span>
<span id="L1714">                                ! penetrate as far as stratification and rotation permit.  The default for now</span>
<span id="L1715">                                ! is 200 m. This is only used if BOTTOMDRAGLAW is true.</span>
<span id="L1716">BBL_MIXING_AS_MAX = True        !   [Boolean] default = True</span>
<span id="L1717">                                ! If true, take the maximum of the diffusivity from the BBL mixing and the other</span>
<span id="L1718">                                ! diffusivities. Otherwise, diffusivity from the BBL_mixing is simply added.</span>
<span id="L1719">USE_LOTW_BBL_DIFFUSIVITY = False !   [Boolean] default = False</span>
<span id="L1720">                                ! If true, uses a simple, imprecise but non-coordinate dependent, model of BBL</span>
<span id="L1721">                                ! mixing diffusivity based on Law of the Wall. Otherwise, uses the original BBL</span>
<span id="L1722">                                ! scheme.</span>
<span id="L1723">DRAG_DIFFUSIVITY_ANSWER_DATE = 99991231 ! default = 99991231</span>
<span id="L1724">                                ! The vintage of the order of arithmetic in the drag diffusivity calculations.</span>
<span id="L1725">                                ! Values above 20250301 use less confusing expressions to set the bottom-drag</span>
<span id="L1726">                                ! generated diffusivity when USE_LOTW_BBL_DIFFUSIVITY is false.</span>
<span id="L1727">DZ_BBL_AVG_MIN = 0.0            !   [m] default = 0.0</span>
<span id="L1728">                                ! A minimal distance over which to average to determine the average bottom</span>
<span id="L1729">                                ! boundary layer density.</span>
<span id="L1730">SIMPLE_TKE_TO_KD = False        !   [Boolean] default = False</span>
<span id="L1731">                                ! If true, uses a simple estimate of Kd/TKE that will work for arbitrary</span>
<span id="L1732">                                ! vertical coordinates. If false, calculates Kd/TKE and bounds based on exact</span>
<span id="L1733">                                ! energetics for an isopycnal layer-formulation.</span>
<span id="L1734"></span>
<span id="L1735">! === module MOM_bkgnd_mixing ===</span>
<span id="L1736">! Adding static vertical background mixing coefficients</span>
<span id="L1737">KD = 1.0E-07                    !   [m2 s-1] default = 0.0</span>
<span id="L1738">                                ! The background diapycnal diffusivity of density in the interior. Zero or the</span>
<span id="L1739">                                ! molecular value, ~1e-7 m2 s-1, may be used.</span>
<span id="L1740">KD_MIN = 1.0E-09                !   [m2 s-1] default = 1.0E-09</span>
<span id="L1741">                                ! The minimum diapycnal diffusivity.</span>
<span id="L1742">BRYAN_LEWIS_DIFFUSIVITY = False !   [Boolean] default = False</span>
<span id="L1743">                                ! If true, use a Bryan &amp; Lewis (JGR 1979) like tanh profile of background</span>
<span id="L1744">                                ! diapycnal diffusivity with depth. This is done via CVMix.</span>
<span id="L1745">HORIZ_VARYING_BACKGROUND = False !   [Boolean] default = False</span>
<span id="L1746">                                ! If true, apply vertically uniform, latitude-dependent background diffusivity,</span>
<span id="L1747">                                ! as described in Danabasoglu et al., 2012</span>
<span id="L1748">PRANDTL_BKGND = 1.0             !   [nondim] default = 1.0</span>
<span id="L1749">                                ! Turbulent Prandtl number used to convert vertical background diffusivities</span>
<span id="L1750">                                ! into viscosities.</span>
<span id="L1751">HENYEY_IGW_BACKGROUND = False   !   [Boolean] default = False</span>
<span id="L1752">                                ! If true, use a latitude-dependent scaling for the near surface background</span>
<span id="L1753">                                ! diffusivity, as described in Harrison &amp; Hallberg, JPO 2008.</span>
<span id="L1754">KD_TANH_LAT_FN = False          !   [Boolean] default = False</span>
<span id="L1755">                                ! If true, use a tanh dependence of Kd_sfc on latitude, like CM2.1/CM2M.  There</span>
<span id="L1756">                                ! is no physical justification for this form, and it can not be used with</span>
<span id="L1757">                                ! HENYEY_IGW_BACKGROUND.</span>
<span id="L1758">KD_MAX = -1.0                   !   [m2 s-1] default = -1.0</span>
<span id="L1759">                                ! The maximum permitted increment for the diapycnal diffusivity from TKE-based</span>
<span id="L1760">                                ! parameterizations, or a negative value for no limit.</span>
<span id="L1761">KD_ADD = 0.0                    !   [m2 s-1] default = 0.0</span>
<span id="L1762">                                ! A uniform diapycnal diffusivity that is added everywhere without any filtering</span>
<span id="L1763">                                ! or scaling.</span>
<span id="L1764">USER_CHANGE_DIFFUSIVITY = False !   [Boolean] default = False</span>
<span id="L1765">                                ! If true, call user-defined code to change the diffusivity.</span>
<span id="L1766">DISSIPATION_MIN = 0.0           !   [W m-3] default = 0.0</span>
<span id="L1767">                                ! The minimum dissipation by which to determine a lower bound of Kd (a floor).</span>
<span id="L1768">DISSIPATION_N0 = 0.0            !   [W m-3] default = 0.0</span>
<span id="L1769">                                ! The intercept when N=0 of the N-dependent expression used to set a minimum</span>
<span id="L1770">                                ! dissipation by which to determine a lower bound of Kd (a floor): A in eps_min</span>
<span id="L1771">                                ! = A + B*N.</span>
<span id="L1772">DISSIPATION_N1 = 0.0            !   [J m-3] default = 0.0</span>
<span id="L1773">                                ! The coefficient multiplying N, following Gargett, used to set a minimum</span>
<span id="L1774">                                ! dissipation by which to determine a lower bound of Kd (a floor): B in eps_min</span>
<span id="L1775">                                ! = A + B*N</span>
<span id="L1776">DISSIPATION_KD_MIN = 0.0        !   [m2 s-1] default = 0.0</span>
<span id="L1777">                                ! The minimum vertical diffusivity applied as a floor.</span>
<span id="L1778">DOUBLE_DIFFUSION = False        !   [Boolean] default = False</span>
<span id="L1779">                                ! If true, increase diffusivities for temperature or salinity based on the</span>
<span id="L1780">                                ! double-diffusive parameterization described in Large et al. (1994).</span>
<span id="L1781"></span>
<span id="L1782">! === module MOM_kappa_shear ===</span>
<span id="L1783">! Parameterization of shear-driven turbulence following Jackson, Hallberg and Legg, JPO 2008</span>
<span id="L1784">USE_JACKSON_PARAM = True        !   [Boolean] default = False</span>
<span id="L1785">                                ! If true, use the Jackson-Hallberg-Legg (JPO 2008) shear mixing</span>
<span id="L1786">                                ! parameterization.</span>
<span id="L1787">VERTEX_SHEAR = True             !   [Boolean] default = False</span>
<span id="L1788">                                ! If true, do the calculations of the shear-driven mixing at the cell vertices</span>
<span id="L1789">                                ! (i.e., the vorticity points).</span>
<span id="L1790">VERTEX_SHEAR_VISCOSITY_BUG = True !   [Boolean] default = True</span>
<span id="L1791">                                ! If true, use a bug in vertex shear that zeros out viscosities at vertices on</span>
<span id="L1792">                                ! coastlines.</span>
<span id="L1793">VERTEX_SHEAR_GEOMETRIC_MEAN = False !   [Boolean] default = False</span>
<span id="L1794">                                ! If true, use a geometric mean for moving diffusivity from vertices to tracer</span>
<span id="L1795">                                ! points.  False uses algebraic mean.</span>
<span id="L1796">VERTEX_SHEAR_THICKNESS_MEAN = False !   [Boolean] default = False</span>
<span id="L1797">                                ! If true, apply thickness weighting to horizontal averagings of diffusivity to</span>
<span id="L1798">                                ! tracer points in the kappa shear solver.</span>
<span id="L1799">RINO_CRIT = 0.25                !   [nondim] default = 0.25</span>
<span id="L1800">                                ! The critical Richardson number for shear mixing.</span>
<span id="L1801">SHEARMIX_RATE = 0.089           !   [nondim] default = 0.089</span>
<span id="L1802">                                ! A nondimensional rate scale for shear-driven entrainment. Jackson et al find</span>
<span id="L1803">                                ! values in the range of 0.085-0.089.</span>
<span id="L1804">MAX_RINO_IT = 50                !   [nondim] default = 50</span>
<span id="L1805">                                ! The maximum number of iterations that may be used to estimate the Richardson</span>
<span id="L1806">                                ! number driven mixing.</span>
<span id="L1807">KD_KAPPA_SHEAR_0 = 1.0E-07      !   [m2 s-1] default = 1.0E-07</span>
<span id="L1808">                                ! The background diffusivity that is used to smooth the density and shear</span>
<span id="L1809">                                ! profiles before solving for the diffusivities.  The default is the greater of</span>
<span id="L1810">                                ! KD and 1e-7 m2 s-1.</span>
<span id="L1811">KD_SEED_KAPPA_SHEAR = 1.0       !   [m2 s-1] default = 1.0</span>
<span id="L1812">                                ! A moderately large seed value of diapycnal diffusivity that is used as a</span>
<span id="L1813">                                ! starting turbulent diffusivity in the iterations to find an energetically</span>
<span id="L1814">                                ! constrained solution for the shear-driven diffusivity.</span>
<span id="L1815">KD_TRUNC_KAPPA_SHEAR = 1.0E-09  !   [m2 s-1] default = 1.0E-09</span>
<span id="L1816">                                ! The value of shear-driven diffusivity that is considered negligible and is</span>
<span id="L1817">                                ! rounded down to 0. The default is 1% of KD_KAPPA_SHEAR_0.</span>
<span id="L1818">FRI_CURVATURE = -0.97           !   [nondim] default = -0.97</span>
<span id="L1819">                                ! The nondimensional curvature of the function of the Richardson number in the</span>
<span id="L1820">                                ! kappa source term in the Jackson et al. scheme.</span>
<span id="L1821">TKE_N_DECAY_CONST = 0.24        !   [nondim] default = 0.24</span>
<span id="L1822">                                ! The coefficient for the decay of TKE due to stratification (i.e. proportional</span>
<span id="L1823">                                ! to N*tke). The values found by Jackson et al. are 0.24-0.28.</span>
<span id="L1824">TKE_SHEAR_DECAY_CONST = 0.14    !   [nondim] default = 0.14</span>
<span id="L1825">                                ! The coefficient for the decay of TKE due to shear (i.e. proportional to</span>
<span id="L1826">                                ! |S|*tke). The values found by Jackson et al. are 0.14-0.12.</span>
<span id="L1827">KAPPA_BUOY_SCALE_COEF = 0.82    !   [nondim] default = 0.82</span>
<span id="L1828">                                ! The coefficient for the buoyancy length scale in the kappa equation.  The</span>
<span id="L1829">                                ! values found by Jackson et al. are in the range of 0.81-0.86.</span>
<span id="L1830">KAPPA_N_OVER_S_SCALE_COEF2 = 0.0 !   [nondim] default = 0.0</span>
<span id="L1831">                                ! The square of the ratio of the coefficients of the buoyancy and shear scales</span>
<span id="L1832">                                ! in the diffusivity equation, Set this to 0 (the default) to eliminate the</span>
<span id="L1833">                                ! shear scale. This is only used if USE_JACKSON_PARAM is true.</span>
<span id="L1834">LZ_RESCALE = 1.0                !   [nondim] default = 1.0</span>
<span id="L1835">                                ! A coefficient to rescale the distance to the nearest solid boundary. This</span>
<span id="L1836">                                ! adjustment is to account for regions where 3 dimensional turbulence prevents</span>
<span id="L1837">                                ! the growth of shear instabilities [nondim].</span>
<span id="L1838">KAPPA_SHEAR_TOL_ERR = 0.1       !   [nondim] default = 0.1</span>
<span id="L1839">                                ! The fractional error in kappa that is tolerated. Iteration stops when changes</span>
<span id="L1840">                                ! between subsequent iterations are smaller than this everywhere in a column.</span>
<span id="L1841">                                ! The peak diffusivities usually converge most rapidly, and have much smaller</span>
<span id="L1842">                                ! errors than this.</span>
<span id="L1843">TKE_BACKGROUND = 0.0            !   [m2 s-2] default = 0.0</span>
<span id="L1844">                                ! A background level of TKE used in the first iteration of the kappa equation.</span>
<span id="L1845">                                ! TKE_BACKGROUND could be 0.</span>
<span id="L1846">KAPPA_SHEAR_ELIM_MASSLESS = True !   [Boolean] default = True</span>
<span id="L1847">                                ! If true, massless layers are merged with neighboring massive layers in this</span>
<span id="L1848">                                ! calculation.  The default is true and I can think of no good reason why it</span>
<span id="L1849">                                ! should be false. This is only used if USE_JACKSON_PARAM is true.</span>
<span id="L1850">MAX_KAPPA_SHEAR_IT = 13         ! default = 13</span>
<span id="L1851">                                ! The maximum number of iterations that may be used to estimate the</span>
<span id="L1852">                                ! time-averaged diffusivity.</span>
<span id="L1853">PRANDTL_TURB = 1.0              !   [nondim] default = 1.0</span>
<span id="L1854">                                ! The turbulent Prandtl number applied to shear instability.</span>
<span id="L1855">KAPPA_SHEAR_MAX_KAP_SRC_CHG = 10.0 !   [nondim] default = 10.0</span>
<span id="L1856">                                ! The maximum permitted increase in the kappa source within an iteration</span>
<span id="L1857">                                ! relative to the local source; this must be greater than 1.  The lower limit</span>
<span id="L1858">                                ! for the permitted fractional decrease is (1 - 0.5/kappa_src_max_chg).  These</span>
<span id="L1859">                                ! limits could perhaps be made dynamic with an improved iterative solver.</span>
<span id="L1860">KAPPA_SHEAR_VERTEX_PSURF_BUG = False !   [Boolean] default = False</span>
<span id="L1861">                                ! If true, do a simple average of the cell surface pressures to get a pressure</span>
<span id="L1862">                                ! at the corner if VERTEX_SHEAR=True.  Otherwise mask out any land points in the</span>
<span id="L1863">                                ! average.</span>
<span id="L1864">KAPPA_SHEAR_ITER_BUG = False    !   [Boolean] default = False</span>
<span id="L1865">                                ! If true, use an older, dimensionally inconsistent estimate of the derivative</span>
<span id="L1866">                                ! of diffusivity with energy in the Newton&#x27;s method iteration.  The bug causes</span>
<span id="L1867">                                ! undercorrections when dz &gt; 1 m.</span>
<span id="L1868">KAPPA_SHEAR_ALL_LAYER_TKE_BUG = False !   [Boolean] default = False</span>
<span id="L1869">                                ! If true, report back the latest estimate of TKE instead of the time average</span>
<span id="L1870">                                ! TKE when there is mass in all layers.  Otherwise always report the time</span>
<span id="L1871">                                ! averaged TKE, as is currently done when there are some massless layers.</span>
<span id="L1872">USE_RESTRICTIVE_TOLERANCE_CHECK = False !   [Boolean] default = False</span>
<span id="L1873">                                ! If true, uses the more restrictive tolerance check to determine if a timestep</span>
<span id="L1874">                                ! is acceptable for the KS_it outer iteration loop.  False uses the original</span>
<span id="L1875">                                ! less restrictive check.</span>
<span id="L1876"></span>
<span id="L1877">! === module MOM_CVMix_shear ===</span>
<span id="L1878">! Parameterization of shear-driven turbulence via CVMix (various options)</span>
<span id="L1879">USE_LMD94 = False               !   [Boolean] default = False</span>
<span id="L1880">                                ! If true, use the Large-McWilliams-Doney (JGR 1994) shear mixing</span>
<span id="L1881">                                ! parameterization.</span>
<span id="L1882">USE_PP81 = False                !   [Boolean] default = False</span>
<span id="L1883">                                ! If true, use the Pacanowski and Philander (JPO 1981) shear mixing</span>
<span id="L1884">                                ! parameterization.</span>
<span id="L1885"></span>
<span id="L1886">! === module MOM_CVMix_ddiff ===</span>
<span id="L1887">! Parameterization of mixing due to double diffusion processes via CVMix</span>
<span id="L1888">USE_CVMIX_DDIFF = False         !   [Boolean] default = False</span>
<span id="L1889">                                ! If true, turns on double diffusive processes via CVMix. Note that double</span>
<span id="L1890">                                ! diffusive processes on viscosity are ignored in CVMix, see</span>
<span id="L1891">                                ! http://cvmix.github.io/ for justification.</span>
<span id="L1892"></span>
<span id="L1893">! === module MOM_diabatic_aux ===</span>
<span id="L1894">! The following parameters are used for auxiliary diabatic processes.</span>
<span id="L1895">RECLAIM_FRAZIL = True           !   [Boolean] default = True</span>
<span id="L1896">                                ! If true, try to use any frazil heat deficit to cool any overlying layers down</span>
<span id="L1897">                                ! to the freezing point, thereby avoiding the creation of thin ice when the SST</span>
<span id="L1898">                                ! is above the freezing point.</span>
<span id="L1899">SALT_EXTRACTION_LIMIT = 0.9999  !   [nondim] default = 0.9999</span>
<span id="L1900">                                ! An upper limit on the fraction of the salt in a layer that can be lost to the</span>
<span id="L1901">                                ! net surface salt fluxes within a timestep.</span>
<span id="L1902">PRESSURE_DEPENDENT_FRAZIL = False !   [Boolean] default = False</span>
<span id="L1903">                                ! If true, use a pressure dependent freezing temperature when making frazil. The</span>
<span id="L1904">                                ! default is false, which will be faster but is inappropriate with ice-shelf</span>
<span id="L1905">                                ! cavities.</span>
<span id="L1906">USE_RIVER_HEAT_CONTENT = False  !   [Boolean] default = False</span>
<span id="L1907">                                ! If true, use the fluxes%runoff_Hflx field to set the heat carried by runoff,</span>
<span id="L1908">                                ! instead of using SST*CP*liq_runoff.</span>
<span id="L1909">USE_CALVING_HEAT_CONTENT = False !   [Boolean] default = False</span>
<span id="L1910">                                ! If true, use the fluxes%calving_Hflx field to set the heat carried by runoff,</span>
<span id="L1911">                                ! instead of using SST*CP*froz_runoff.</span>
<span id="L1912">DO_BRINE_PLUME = False          !   [Boolean] default = False</span>
<span id="L1913">                                ! If true, use a brine plume parameterization from Nguyen et al., 2009.</span>
<span id="L1914">VAR_PEN_SW = False              !   [Boolean] default = False</span>
<span id="L1915">                                ! If true, use one of the CHL_A schemes specified by OPACITY_SCHEME to determine</span>
<span id="L1916">                                ! the e-folding depth of incoming short wave radiation.</span>
<span id="L1917"></span>
<span id="L1918">! === module MOM_regularize_layers ===</span>
<span id="L1919">REGULARIZE_SURFACE_LAYERS = False !   [Boolean] default = False</span>
<span id="L1920">                                ! If defined, vertically restructure the near-surface layers when they have too</span>
<span id="L1921">                                ! much lateral variations to allow for sensible lateral barotropic transports.</span>
<span id="L1922"></span>
<span id="L1923">! === module MOM_opacity ===</span>
<span id="L1924">EXP_OPACITY_SCHEME = &quot;SINGLE_EXP&quot; ! default = &quot;SINGLE_EXP&quot;</span>
<span id="L1925">                                ! This character string specifies which exponential opacity scheme to utilize.</span>
<span id="L1926">                                ! Currently valid options include:</span>
<span id="L1927">                                !        SINGLE_EXP - Single Exponent decay.</span>
<span id="L1928">                                !        DOUBLE_EXP - Double Exponent decay.</span>
<span id="L1929">PEN_SW_SCALE = 0.0              !   [m] default = 0.0</span>
<span id="L1930">                                ! The vertical absorption e-folding depth of the penetrating shortwave</span>
<span id="L1931">                                ! radiation.</span>
<span id="L1932">PEN_SW_FRAC = 0.0               !   [nondim] default = 0.0</span>
<span id="L1933">                                ! The fraction of the shortwave radiation that penetrates below the surface.</span>
<span id="L1934">PEN_SW_NBANDS = 1               ! default = 1</span>
<span id="L1935">                                ! The number of bands of penetrating shortwave radiation.</span>
<span id="L1936">OPTICS_ANSWER_DATE = 99991231   ! default = 99991231</span>
<span id="L1937">                                ! The vintage of the order of arithmetic and expressions in the optics</span>
<span id="L1938">                                ! calculations.  Values below 20190101 recover the answers from the end of 2018,</span>
<span id="L1939">                                ! while higher values use updated and more robust forms of the same expressions.</span>
<span id="L1940">PEN_SW_FLUX_ABSORB = 2.5E-11    !   [degC m s-1] default = 2.5E-11</span>
<span id="L1941">                                ! A minimum remaining shortwave heating rate that will be simply absorbed in the</span>
<span id="L1942">                                ! next sufficiently thick layers for computational efficiency, instead of</span>
<span id="L1943">                                ! continuing to penetrate.  The default, 2.5e-11 degC m s-1, is about 1e-4 W m-2</span>
<span id="L1944">                                ! or 0.08 degC m century-1, but 0 is also a valid value.</span>
<span id="L1945">PEN_SW_ABSORB_MINTHICK = 1.0    !   [m] default = 1.0</span>
<span id="L1946">                                ! A thickness that is used to absorb the remaining penetrating shortwave heat</span>
<span id="L1947">                                ! flux when it drops below PEN_SW_FLUX_ABSORB.</span>
<span id="L1948">OPACITY_LAND_VALUE = 10.0       !   [m-1] default = 10.0</span>
<span id="L1949">                                ! The value to use for opacity over land. The default is 10 m-1 - a value for</span>
<span id="L1950">                                ! muddy water.</span>
<span id="L1951"></span>
<span id="L1952">! === module MOM_tracer_advect ===</span>
<span id="L1953">TRACER_ADVECTION_SCHEME = &quot;PLM&quot; ! default = &quot;PLM&quot;</span>
<span id="L1954">                                ! The horizontal transport scheme for tracers:</span>
<span id="L1955">                                !   PLM    - Piecewise Linear Method</span>
<span id="L1956">                                !   PPM:H3 - Piecewise Parabolic Method (Huyhn 3rd order)</span>
<span id="L1957">                                !   PPM    - Piecewise Parabolic Method (Colella-Woodward)</span>
<span id="L1958"></span>
<span id="L1959">! === module MOM_tracer_hor_diff ===</span>
<span id="L1960">KHTR = 0.0                      !   [m2 s-1] default = 0.0</span>
<span id="L1961">                                ! The background along-isopycnal tracer diffusivity.</span>
<span id="L1962">KHTR_MIN = 0.0                  !   [m2 s-1] default = 0.0</span>
<span id="L1963">                                ! The minimum along-isopycnal tracer diffusivity.</span>
<span id="L1964">KHTR_MAX = 0.0                  !   [m2 s-1] default = 0.0</span>
<span id="L1965">                                ! The maximum along-isopycnal tracer diffusivity. Set to a positive value to</span>
<span id="L1966">                                ! activate.</span>
<span id="L1967">KHTR_PASSIVITY_COEFF = 0.0      !   [nondim] default = 0.0</span>
<span id="L1968">                                ! The coefficient that scales deformation radius over grid-spacing in passivity,</span>
<span id="L1969">                                ! where passivity is the ratio between along isopycnal mixing of tracers to</span>
<span id="L1970">                                ! thickness mixing. A non-zero value enables this parameterization.</span>
<span id="L1971">KHTR_PASSIVITY_MIN = 0.5        !   [nondim] default = 0.5</span>
<span id="L1972">                                ! The minimum passivity which is the ratio between along isopycnal mixing of</span>
<span id="L1973">                                ! tracers to thickness mixing.</span>
<span id="L1974">DIFFUSE_ML_TO_INTERIOR = False  !   [Boolean] default = False</span>
<span id="L1975">                                ! If true, enable epipycnal mixing between the surface boundary layer and the</span>
<span id="L1976">                                ! interior.</span>
<span id="L1977">CHECK_DIFFUSIVE_CFL = False     !   [Boolean] default = False</span>
<span id="L1978">                                ! If true, use enough iterations the diffusion to ensure that the diffusive</span>
<span id="L1979">                                ! equivalent of the CFL limit is not violated.  If false, always use the greater</span>
<span id="L1980">                                ! of 1 or MAX_TR_DIFFUSION_CFL iteration.</span>
<span id="L1981">MAX_TR_DIFFUSION_CFL = -1.0     !   [nondim] default = -1.0</span>
<span id="L1982">                                ! If positive, locally limit the along-isopycnal tracer diffusivity to keep the</span>
<span id="L1983">                                ! diffusive CFL locally at or below this value.  The number of diffusive</span>
<span id="L1984">                                ! iterations is often this value or the next greater integer.</span>
<span id="L1985">RECALC_NEUTRAL_SURF = False     !   [Boolean] default = False</span>
<span id="L1986">                                ! If true, then recalculate the neutral surfaces if the</span>
<span id="L1987">                                ! diffusive CFL is exceeded. If false, assume that the</span>
<span id="L1988">                                ! positions of the surfaces do not change</span>
<span id="L1989"></span>
<span id="L1990">! === module MOM_neutral_diffusion ===</span>
<span id="L1991">! This module implements neutral diffusion of tracers</span>
<span id="L1992">USE_NEUTRAL_DIFFUSION = False   !   [Boolean] default = False</span>
<span id="L1993">                                ! If true, enables the neutral diffusion module.</span>
<span id="L1994"></span>
<span id="L1995">! === module MOM_hor_bnd_diffusion ===</span>
<span id="L1996">! This module implements horizontal diffusion of tracers near boundaries</span>
<span id="L1997">USE_HORIZONTAL_BOUNDARY_DIFFUSION = False !   [Boolean] default = False</span>
<span id="L1998">                                ! If true, enables the horizontal boundary tracer&#x27;s diffusion module.</span>
<span id="L1999">OBSOLETE_DIAGNOSTIC_IS_FATAL = True !   [Boolean] default = True</span>
<span id="L2000">                                ! If an obsolete diagnostic variable appears in the diag_table, cause a FATAL</span>
<span id="L2001">                                ! error rather than issue a WARNING.</span>
<span id="L2002"></span>
<span id="L2003">! === module MOM_sum_output ===</span>
<span id="L2004">CALCULATE_APE = True            !   [Boolean] default = True</span>
<span id="L2005">                                ! If true, calculate the available potential energy of the interfaces.  Setting</span>
<span id="L2006">                                ! this to false reduces the memory footprint of high-PE-count models</span>
<span id="L2007">                                ! dramatically.</span>
<span id="L2008">WRITE_STOCKS = True             !   [Boolean] default = True</span>
<span id="L2009">                                ! If true, write the integrated tracer amounts to stdout when the energy files</span>
<span id="L2010">                                ! are written.</span>
<span id="L2011">MAXTRUNC = 0                    !   [truncations save_interval-1] default = 0</span>
<span id="L2012">                                ! The run will be stopped, and the day set to a very large value if the velocity</span>
<span id="L2013">                                ! is truncated more than MAXTRUNC times between energy saves.  Set MAXTRUNC to 0</span>
<span id="L2014">                                ! to stop if there is any truncation of velocities.</span>
<span id="L2015">MAX_ENERGY = 0.0                !   [m2 s-2] default = 0.0</span>
<span id="L2016">                                ! The maximum permitted average energy per unit mass; the model will be stopped</span>
<span id="L2017">                                ! if there is more energy than this.  If zero or negative, this is set to</span>
<span id="L2018">                                ! 10*MAXVEL^2.</span>
<span id="L2019">MAXVEL = 3.0E+08                !   [m s-1] default = 3.0E+08</span>
<span id="L2020">                                ! The maximum velocity allowed before the velocity components are truncated.</span>
<span id="L2021">ENERGYFILE = &quot;ocean.stats&quot;      ! default = &quot;ocean.stats&quot;</span>
<span id="L2022">                                ! The file to use to write the energies and globally summed diagnostics.</span>
<span id="L2023">DATE_STAMPED_STDOUT = True      !   [Boolean] default = True</span>
<span id="L2024">                                ! If true, use dates (not times) in messages to stdout</span>
<span id="L2025">ISO_DATE_STAMPED_STDOUT = False !   [Boolean] default = False</span>
<span id="L2026">                                ! If true, use ISO formatted dates in messages to stdout</span>
<span id="L2027">TIMEUNIT = 8.64E+04             !   [s] default = 8.64E+04</span>
<span id="L2028">                                ! The time unit in seconds a number of input fields</span>
<span id="L2029">READ_DEPTH_LIST = False         !   [Boolean] default = False</span>
<span id="L2030">                                ! Read the depth list from a file if it exists or create that file otherwise.</span>
<span id="L2031">DEPTH_LIST_MIN_INC = 1.0E-10    !   [m] default = 1.0E-10</span>
<span id="L2032">                                ! The minimum increment between the depths of the entries in the depth-list</span>
<span id="L2033">                                ! file.</span>
<span id="L2034">ENERGYSAVEDAYS = 0.05           !   [days] default = 1.0</span>
<span id="L2035">                                ! The interval in units of TIMEUNIT between saves of the energies of the run and</span>
<span id="L2036">                                ! other globally summed diagnostics.</span>
<span id="L2037">ENERGYSAVEDAYS_GEOMETRIC = 0.0  !   [days] default = 0.0</span>
<span id="L2038">                                ! The starting interval in units of TIMEUNIT for the first call to save the</span>
<span id="L2039">                                ! energies of the run and other globally summed diagnostics. The interval</span>
<span id="L2040">                                ! increases by a factor of 2. after each call to write_energy.</span>
<span id="L2041"></span>
<span id="L2042">! === module ocean_stochastics_init ===</span>
<span id="L2043">DO_SPPT = False                 !   [Boolean] default = False</span>
<span id="L2044">                                ! If true, then stochastically perturb the thermodynamic tendencies of T,S, and</span>
<span id="L2045">                                ! h.  Amplitude and correlations are controlled by the nam_stoch namelist in the</span>
<span id="L2046">                                ! UFS model only.</span>
<span id="L2047">DO_SKEB = False                 !   [Boolean] default = False</span>
<span id="L2048">                                ! If true, then stochastically perturb the currents using the stochastic kinetic</span>
<span id="L2049">                                ! energy backscatter scheme.</span>
<span id="L2050">PERT_EPBL = False               !   [Boolean] default = False</span>
<span id="L2051">                                ! If true, then stochastically perturb the kinetic energy production and</span>
<span id="L2052">                                ! dissipation terms.  Amplitude and correlations are controlled by the nam_stoch</span>
<span id="L2053">                                ! namelist in the UFS model only.</span>
<span id="L2054">STOCHASTICS_ANSWER_DATE = 20250101 ! default = 20250101</span>
<span id="L2055">                                ! The vintage of the order of arithmetic in the stochastics calculations.</span>
<span id="L2056">                                ! Values below 20250701 recover the answers from early in 2025, while higher</span>
<span id="L2057">                                ! values use expressions that have been refactored for rotational symmetry.</span>
<span id="L2058"></span>
<span id="L2059">! === module MOM_surface_forcing ===</span>
<span id="L2060">VARIABLE_WINDS = True           !   [Boolean] default = True</span>
<span id="L2061">                                ! If true, the winds vary in time after the initialization.</span>
<span id="L2062">VARIABLE_BUOYFORCE = True       !   [Boolean] default = True</span>
<span id="L2063">                                ! If true, the buoyancy forcing varies in time after the initialization of the</span>
<span id="L2064">                                ! model.</span>
<span id="L2065">BUOY_CONFIG = &quot;const&quot;           ! default = &quot;zero&quot;</span>
<span id="L2066">                                ! The character string that indicates how buoyancy forcing is specified.  Valid</span>
<span id="L2067">                                ! options include (file), (data_override), (zero), (const), (linear), (MESO),</span>
<span id="L2068">                                ! (SCM_CVmix_tests), (BFB), (dumbbell), (USER) and (NONE).</span>
<span id="L2069">SENSIBLE_HEAT_FLUX = 0.0        !   [W/m2]</span>
<span id="L2070">                                ! A constant heat forcing (positive into ocean) applied through the sensible</span>
<span id="L2071">                                ! heat flux field.</span>
<span id="L2072">WIND_CONFIG = &quot;ideal_hurr&quot;      ! default = &quot;zero&quot;</span>
<span id="L2073">                                ! The character string that indicates how wind forcing is specified.  Valid</span>
<span id="L2074">                                ! options include (file), (data_override), (2gyre), (1gyre), (gyres), (zero),</span>
<span id="L2075">                                ! (const), (Neverworld), (scurves), (ideal_hurr), (SCM_CVmix_tests) and (USER).</span>
<span id="L2076">RESTOREBUOY = False             !   [Boolean] default = False</span>
<span id="L2077">                                ! If true, the buoyancy fluxes drive the model back toward some specified</span>
<span id="L2078">                                ! surface state with a rate given by FLUXCONST.</span>
<span id="L2079">LATENT_HEAT_FUSION = 3.34E+05   !   [J/kg] default = 3.34E+05</span>
<span id="L2080">                                ! The latent heat of fusion.</span>
<span id="L2081">LATENT_HEAT_VAPORIZATION = 2.5E+06 !   [J/kg] default = 2.5E+06</span>
<span id="L2082">                                ! The latent heat of fusion.</span>
<span id="L2083">GUST_CONST = 0.0                !   [Pa] default = 0.0</span>
<span id="L2084">                                ! The background gustiness in the winds.</span>
<span id="L2085">USTAR_GUSTLESS_BUG = False      !   [Boolean] default = False</span>
<span id="L2086">                                ! If true include a bug in the time-averaging of the gustless wind friction</span>
<span id="L2087">                                ! velocity</span>
<span id="L2088">READ_GUST_2D = False            !   [Boolean] default = False</span>
<span id="L2089">                                ! If true, use a 2-dimensional gustiness supplied from an input file</span>
<span id="L2090"></span>
<span id="L2091">! === module idealized_hurricane ===</span>
<span id="L2092">IDL_HURR_RHO_AIR = 1.2          !   [kg/m3] default = 1.2</span>
<span id="L2093">                                ! Air density used to compute the idealized hurricane wind profile.</span>
<span id="L2094">IDL_HURR_AMBIENT_PRESSURE = 1.012E+05 !   [Pa] default = 1.012E+05</span>
<span id="L2095">                                ! Ambient pressure used in the idealized hurricane wind profile.</span>
<span id="L2096">IDL_HURR_CENTRAL_PRESSURE = 9.68E+04 !   [Pa] default = 9.68E+04</span>
<span id="L2097">                                ! Central pressure used in the idealized hurricane wind profile.</span>
<span id="L2098">IDL_HURR_RAD_MAX_WIND = 5.0E+04 !   [m] default = 5.0E+04</span>
<span id="L2099">                                ! Radius of maximum winds used in the idealized hurricane wind profile.</span>
<span id="L2100">IDL_HURR_RAD_EDGE = 10.0        !   [nondim] default = 10.0</span>
<span id="L2101">                                ! Radius of the edge of the hurricane, normalized by the radius of maximum</span>
<span id="L2102">                                ! winds.</span>
<span id="L2103">IDL_HURR_RAD_AMBIENT = 15.0     !   [nondim] default = 12.0</span>
<span id="L2104">                                ! Radius at which the winds are at their ambient background values, normalized</span>
<span id="L2105">                                ! by the radius of maximum winds.</span>
<span id="L2106">IDL_HURR_MAX_WIND = 50.0        !   [m/s] default = 65.0</span>
<span id="L2107">                                ! Maximum wind speed used in the idealized hurricane wind profile.</span>
<span id="L2108">IDL_HURR_TRAN_SPEED = 5.0       !   [m/s] default = 5.0</span>
<span id="L2109">                                ! Translation speed of hurricane used in the idealized hurricane wind profile.</span>
<span id="L2110">IDL_HURR_TRAN_DIR = 180.0       !   [degrees] default = 180.0</span>
<span id="L2111">                                ! Translation direction (towards) of hurricane used in the idealized hurricane</span>
<span id="L2112">                                ! wind profile.</span>
<span id="L2113">IDL_HURR_X0 = 3.432E+06         !   [m] default = 0.0</span>
<span id="L2114">                                ! Idealized Hurricane initial X position</span>
<span id="L2115">IDL_HURR_Y0 = 9.0E+05           !   [m] default = 0.0</span>
<span id="L2116">                                ! Idealized Hurricane initial Y position</span>
<span id="L2117">IDL_HURR_TAU_CURR_REL = False   !   [Boolean] default = False</span>
<span id="L2118">                                ! Current relative stress switch used in the idealized hurricane wind profile.</span>
<span id="L2119">IDL_HURR_AXI_INFLOW_0 = -14.33  !   [degrees] default = -14.33</span>
<span id="L2120">                                ! The zero-radius asymmetry, zero-speed intercept of the axisymmetric inflow</span>
<span id="L2121">                                ! angle for the parametric idealized hurricane.</span>
<span id="L2122">IDL_HURR_AXI_INFLOW_RNORM = -0.9 !   [degrees] default = -0.9</span>
<span id="L2123">                                ! The normalized radius dependence of the axisymmetric inflow angle for the</span>
<span id="L2124">                                ! parametric idealized hurricane.</span>
<span id="L2125">IDL_HURR_AXI_INFLOW_MAX_SPEED = -0.09 !   [degrees s m-1] default = -0.09</span>
<span id="L2126">                                ! The maximum wind speed dependence of the axisymmetric inflow angle for the</span>
<span id="L2127">                                ! parametric idealized hurricane.</span>
<span id="L2128">IDL_HURR_ASYM_INFLOW_0 = 0.14   !   [degrees] default = 0.14</span>
<span id="L2129">                                ! The zero-radius, zero-speed intercept of the normalized inflow angle asymmetry</span>
<span id="L2130">                                ! for the parametric idealized hurricane.</span>
<span id="L2131">IDL_HURR_ASYM_INFLOW_RNORM = 0.04 !   [degrees] default = 0.04</span>
<span id="L2132">                                ! The normalized radius dependence of the normalized inflow angle asymmetry for</span>
<span id="L2133">                                ! the parametric idealized hurricane.</span>
<span id="L2134">IDL_HURR_ASYM_INFLOW_TR_SPEED = 0.05 !   [degrees s m-1] default = 0.05</span>
<span id="L2135">                                ! The translation speed dependence of the normalized inflow angle asymmetry for</span>
<span id="L2136">                                ! the parametric idealized hurricane.</span>
<span id="L2137">IDL_HURR_INFLOW_DANGLE_0 = 85.31 !   [degrees] default = 85.31</span>
<span id="L2138">                                ! The zero-radius, zero-speed intercept of the angle difference between the</span>
<span id="L2139">                                ! translation direction and the inflow direction for the parametric idealized</span>
<span id="L2140">                                ! hurricane.</span>
<span id="L2141">IDL_HURR_INFLOW_DANGLE_RNORM = 6.88 !   [degrees] default = 6.88</span>
<span id="L2142">                                ! The normalized radius dependence of the angle difference between the</span>
<span id="L2143">                                ! translation direction and the inflow direction for the parametric idealized</span>
<span id="L2144">                                ! hurricane.</span>
<span id="L2145">IDL_HURR_INFLOW_DANGLE_TR_SPEED = -9.6 !   [degrees s m-1] default = -9.6</span>
<span id="L2146">                                ! The translation speed dependence of the angle difference between the</span>
<span id="L2147">                                ! translation direction and the inflow direction for the parametric idealized</span>
<span id="L2148">                                ! hurricane.</span>
<span id="L2149">IDL_HURR_SCM_BR_BENCH = False   !   [Boolean] default = False</span>
<span id="L2150">                                ! Single column mode benchmark case switch, which is invoking a modification</span>
<span id="L2151">                                ! (bug) in the wind profile meant to reproduce a previous implementation.</span>
<span id="L2152">IDL_HURR_SCM = False            !   [Boolean] default = False</span>
<span id="L2153">                                ! Single Column mode switch used in the SCM idealized hurricane wind profile.</span>
<span id="L2154">IDL_HURR_SCM_LOCY = 5.0E+04     !   [m] default = 5.0E+04</span>
<span id="L2155">                                ! Y distance of station used in the SCM idealized hurricane wind profile.</span>
<span id="L2156">IDL_HURR_ANSWER_DATE = 99991231 ! default = 99991231</span>
<span id="L2157">                                ! The vintage of the expressions in the idealized hurricane test case.  Values</span>
<span id="L2158">                                ! below 20190101 recover the answers from the end of 2018, while higher values</span>
<span id="L2159">                                ! use expressions that are rescalable and respect rotational symmetry.</span>
<span id="L2160">IDL_HURR_CD_CALM = 0.0012       !   [nondim] default = 0.0012</span>
<span id="L2161">                                ! The drag coefficient with weak relative winds for the simple drag coefficient</span>
<span id="L2162">                                ! expression used with the idealized hurricane.</span>
<span id="L2163">IDL_HURR_CD_CALM_SPEED = 11.0   !   [m s-1] default = 11.0</span>
<span id="L2164">                                ! The relative wind speed below which the drag coefficient takes its calm value</span>
<span id="L2165">                                ! for the simple drag coefficient expression used with the idealized hurricane.</span>
<span id="L2166">IDL_HURR_CD_WINDY = 0.0018      !   [nondim] default = 0.0018</span>
<span id="L2167">                                ! The drag coefficient with strong relative winds for the simple drag</span>
<span id="L2168">                                ! coefficient expression used with the idealized hurricane.</span>
<span id="L2169">IDL_HURR_CD_WINDY_SPEED = 20.0  !   [m s-1] default = 20.0</span>
<span id="L2170">                                ! The relative wind speed below which the drag coefficient takes its windy value</span>
<span id="L2171">                                ! for the simple drag coefficient expression used with the idealized hurricane.</span>
<span id="L2172">IDL_HURR_CD_CONTINUOUS = False  !   [Boolean] default = False</span>
<span id="L2173">                                ! If true, use a continuous form for the simple drag coefficient as a function</span>
<span id="L2174">                                ! of wind speed with the idealized hurricane.  When this is false, the linear</span>
<span id="L2175">                                ! shape for the mid-range wind speeds is specified separately.</span>
<span id="L2176">IDL_HURR_CD_DCD_DU10 = 0.065    !   [s m-1] default = 0.065</span>
<span id="L2177">                                ! The partial derivative of the drag coefficient times 1000 with the 10 m wind</span>
<span id="L2178">                                ! speed for the simple drag coefficient expression used with the idealized</span>
<span id="L2179">                                ! hurricane.</span>
<span id="L2180">IDL_HURR_CD_INTERCEPT = 0.49    !   [nondim] default = 0.49</span>
<span id="L2181">                                ! The zero-wind intercept times 1000 of the linear fit for the drag coefficient</span>
<span id="L2182">                                ! for the intermediate speeds where there is a linear dependence on the 10 m</span>
<span id="L2183">                                ! wind speed for the simple drag coefficient expression used with the idealized</span>
<span id="L2184">                                ! hurricane.</span>
<span id="L2185"></span>
<span id="L2186">! === module MOM_restart ===</span>
<span id="L2187">USE_WAVES = False               !   [Boolean] default = False</span>
<span id="L2188">                                ! If true, enables surface wave modules.</span>
<span id="L2189"></span>
<span id="L2190">! === module MOM_main (MOM_driver) ===</span>
<span id="L2191">DT_FORCING = 300.0              !   [s] default = 300.0</span>
<span id="L2192">                                ! The time step for changing forcing, coupling with other components, or</span>
<span id="L2193">                                ! potentially writing certain diagnostics. The default value is given by DT.</span>
<span id="L2194">DAYMAX = 0.05                   !   [days]</span>
<span id="L2195">                                ! The final time of the whole simulation, in units of TIMEUNIT seconds.  This</span>
<span id="L2196">                                ! also sets the potential end time of the present run segment if the end time is</span>
<span id="L2197">                                ! not set via ocean_solo_nml in input.nml.</span>
<span id="L2198">SINGLE_STEPPING_CALL = True     !   [Boolean] default = True</span>
<span id="L2199">                                ! If true, advance the state of MOM with a single step including both dynamics</span>
<span id="L2200">                                ! and thermodynamics.  If false the two phases are advanced with separate calls.</span>
<span id="L2201">RESTART_CONTROL = 3             ! default = 1</span>
<span id="L2202">                                ! An integer whose bits encode which restart files are written. Add 2 (bit 1)</span>
<span id="L2203">                                ! for a time-stamped file, and odd (bit 0) for a non-time-stamped file. A</span>
<span id="L2204">                                ! non-time-stamped restart file is saved at the end of the run segment for any</span>
<span id="L2205">                                ! non-negative value.</span>
<span id="L2206">RESTINT = 0.0                   !   [days] default = 0.0</span>
<span id="L2207">                                ! The interval between saves of the restart file in units of TIMEUNIT.  Use 0</span>
<span id="L2208">                                ! (the default) to not save incremental restart files at all.</span>
<span id="L2209">WRITE_CPU_STEPS = 1000          ! default = 1000</span>
<span id="L2210">                                ! The number of coupled timesteps between writing the cpu time. If this is not</span>
<span id="L2211">                                ! positive, do not check cpu time, and the segment run-length can not be set via</span>
<span id="L2212">                                ! an elapsed CPU time.</span>
<span id="L2213"></span>
<span id="L2214">! === module MOM_write_cputime ===</span>
<span id="L2215">MAXCPU = -1.0                   !   [wall-clock seconds] default = -1.0</span>
<span id="L2216">                                ! The maximum amount of cpu time per processor for which MOM should run before</span>
<span id="L2217">                                ! saving a restart file and quitting with a return value that indicates that a</span>
<span id="L2218">                                ! further run is required to complete the simulation. If automatic restarts are</span>
<span id="L2219">                                ! not desired, use a negative value for MAXCPU.  MAXCPU has units of wall-clock</span>
<span id="L2220">                                ! seconds, so the actual CPU time used is larger by a factor of the number of</span>
<span id="L2221">                                ! processors used.</span>
<span id="L2222">CPU_TIME_FILE = &quot;CPU_stats&quot;     ! default = &quot;CPU_stats&quot;</span>
<span id="L2223">                                ! The file into which CPU time is written.</span>
<span id="L2224"></span>
<span id="L2225">! === module MOM_file_parser ===</span>
<span id="L2226">SEND_LOG_TO_STDOUT = False      !   [Boolean] default = False</span>
<span id="L2227">                                ! If true, all log messages are also sent to stdout.</span>
<span id="L2228">DOCUMENT_FILE = &quot;MOM_parameter_doc&quot; ! default = &quot;MOM_parameter_doc&quot;</span>
<span id="L2229">                                ! The basename for files where run-time parameters, their settings, units and</span>
<span id="L2230">                                ! defaults are documented. Blank will disable all parameter documentation.</span>
<span id="L2231">COMPLETE_DOCUMENTATION = True   !   [Boolean] default = True</span>
<span id="L2232">                                ! If true, all run-time parameters are documented in MOM_parameter_doc.all .</span>
<span id="L2233">MINIMAL_DOCUMENTATION = True    !   [Boolean] default = True</span>
<span id="L2234">                                ! If true, non-default run-time parameters are documented in</span>
<span id="L2235">                                ! MOM_parameter_doc.short .</span>
</pre>
