---
search:
  exclude: true
---

# DOME: MOM_parameter_doc.all

Every MOM6 parameter of the tested run of [DOME](../mom6examples/DOME.md), as MOM6 wrote it to `MOM_parameter_doc.all` in the run's output folder. Line numbers match the file.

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
<span id="L13">ENABLE_THERMODYNAMICS = False   !   [Boolean] default = True</span>
<span id="L14">                                ! If true, Temperature and salinity are used as state variables.</span>
<span id="L15">USE_EOS = False                 !   [Boolean] default = False</span>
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
<span id="L39">USE_REGRIDDING = False          !   [Boolean] default = False</span>
<span id="L40">                                ! If True, use the ALE algorithm (regridding/remapping). If False, use the</span>
<span id="L41">                                ! layered isopycnal algorithm.</span>
<span id="L42">BULKMIXEDLAYER = False          !   [Boolean] default = False</span>
<span id="L43">                                ! If true, use a Kraus-Turner-like bulk mixed layer with transitional buffer</span>
<span id="L44">                                ! layers.  Layers 1 through NKML+NKBL have variable densities. There must be at</span>
<span id="L45">                                ! least NKML+NKBL+1 layers if BULKMIXEDLAYER is true. BULKMIXEDLAYER can not be</span>
<span id="L46">                                ! used with USE_REGRIDDING. The default is influenced by ENABLE_THERMODYNAMICS.</span>
<span id="L47">USE_POROUS_BARRIER = False      !   [Boolean] default = False</span>
<span id="L48">                                ! If true, use porous barrier to constrain the widths and face areas at the</span>
<span id="L49">                                ! edges of the grid cells.</span>
<span id="L50">BATHYMETRY_AT_VEL = False       !   [Boolean] default = False</span>
<span id="L51">                                ! If true, there are separate values for the basin depths at velocity points.</span>
<span id="L52">                                ! Otherwise the effects of topography are entirely determined from thickness</span>
<span id="L53">                                ! points.</span>
<span id="L54">ENABLE_BUGS_BY_DEFAULT = True   !   [Boolean] default = True</span>
<span id="L55">                                ! If true, the defaults for certain recently added bug-fix flags are set to</span>
<span id="L56">                                ! recreate the bugs so that the code can be moved forward without changing</span>
<span id="L57">                                ! answers for existing configurations.  The defaults for groups of bug-fix flags</span>
<span id="L58">                                ! are periodically changed to correct the bugs, at which point this parameter</span>
<span id="L59">                                ! will no longer be used to set their default.  Setting this to false means that</span>
<span id="L60">                                ! bugs are only used if they are actively selected, but it also means that</span>
<span id="L61">                                ! answers may change when code is updated due to newly found bugs.</span>
<span id="L62">DT = 1200.0                     !   [s]</span>
<span id="L63">                                ! The (baroclinic) dynamics time step.  The time-step that is actually used will</span>
<span id="L64">                                ! be an integer fraction of the forcing time-step (DT_FORCING in ocean-only mode</span>
<span id="L65">                                ! or the coupling timestep in coupled mode.)</span>
<span id="L66">DT_THERM = 3600.0               !   [s] default = 1200.0</span>
<span id="L67">                                ! The thermodynamic time step. Ideally DT_THERM should be an integer multiple of</span>
<span id="L68">                                ! DT and of DT_TRACER_ADVECT and less than the forcing or coupling time-step.</span>
<span id="L69">                                ! However, if THERMO_SPANS_COUPLING is true, DT_THERM can be an integer multiple</span>
<span id="L70">                                ! of the coupling timestep. By default DT_THERM is set to DT.</span>
<span id="L71">THERMO_SPANS_COUPLING = False   !   [Boolean] default = False</span>
<span id="L72">                                ! If true, the MOM will take thermodynamic timesteps that can be longer than the</span>
<span id="L73">                                ! coupling timestep. The actual thermodynamic timestep that is used in this case</span>
<span id="L74">                                ! is the largest integer multiple of the coupling timestep that is less than or</span>
<span id="L75">                                ! equal to DT_THERM.</span>
<span id="L76">DT_TRACER_ADVECT = 3600.0       !   [s] default = 3600.0</span>
<span id="L77">                                ! The tracer advection time step. Ideally DT_TRACER_ADVECT should be an integer</span>
<span id="L78">                                ! multiple of DT, less than DT_THERM, and less than the forcing or coupling</span>
<span id="L79">                                ! time-step. However, if TRADV_SPANS_COUPLING is true, DT_TRACER_ADVECT can be</span>
<span id="L80">                                ! longer than the coupling timestep. By default DT_TRACER_ADVECT is set to</span>
<span id="L81">                                ! DT_THERM.</span>
<span id="L82">TRADV_SPANS_COUPLING = False    !   [Boolean] default = False</span>
<span id="L83">                                ! If true, the MOM will take tracer advection timesteps that can be longer than</span>
<span id="L84">                                ! the coupling timestep. The actual tracer advection timestep that is used in</span>
<span id="L85">                                ! this case is the largest integer multiple of the coupling timestep that is</span>
<span id="L86">                                ! less than or equal to DT_TRACER_ADVECT.</span>
<span id="L87">THICKNESSDIFFUSE = True         !   [Boolean] default = False</span>
<span id="L88">                                ! If true, isopycnal surfaces are diffused with a Laplacian coefficient of KHTH.</span>
<span id="L89">APPLY_INTERFACE_FILTER = False  !   [Boolean] default = False</span>
<span id="L90">                                ! If true, model interface heights are subjected to a grid-scale dependent</span>
<span id="L91">                                ! spatial smoothing, often with biharmonic filter.</span>
<span id="L92">THICKNESSDIFFUSE_FIRST = False  !   [Boolean] default = False</span>
<span id="L93">                                ! If true, do thickness diffusion or interface height smoothing before dynamics.</span>
<span id="L94">                                ! This is only used if THICKNESSDIFFUSE or APPLY_INTERFACE_FILTER is true.</span>
<span id="L95">HMIX_SFC_PROP = 1.0             !   [m] default = 1.0</span>
<span id="L96">                                ! If BULKMIXEDLAYER is false, HMIX_SFC_PROP is the depth over which to average</span>
<span id="L97">                                ! to find surface properties like SST and SSS or density (but not surface</span>
<span id="L98">                                ! velocities).</span>
<span id="L99">HMIX_UV_SFC_PROP = 0.0          !   [m] default = 0.0</span>
<span id="L100">                                ! If BULKMIXEDLAYER is false, HMIX_UV_SFC_PROP is the depth over which to</span>
<span id="L101">                                ! average to find surface flow properties, SSU, SSV. A non-positive value</span>
<span id="L102">                                ! indicates no averaging.</span>
<span id="L103">HFREEZE = -1.0                  !   [m] default = -1.0</span>
<span id="L104">                                ! If HFREEZE &gt; 0, melt potential will be computed. The actual depth over which</span>
<span id="L105">                                ! melt potential is computed will be min(HFREEZE, OBLD), where OBLD is the</span>
<span id="L106">                                ! boundary layer depth. If HFREEZE &lt;= 0 (default), melt potential will not be</span>
<span id="L107">                                ! computed.</span>
<span id="L108">INTERPOLATE_P_SURF = False      !   [Boolean] default = False</span>
<span id="L109">                                ! If true, linearly interpolate the surface pressure over the coupling time</span>
<span id="L110">                                ! step, using the specified value at the end of the step.</span>
<span id="L111">DTBT_RESET_PERIOD = 8.64E+04    !   [s] default = 3600.0</span>
<span id="L112">                                ! The period between recalculations of DTBT (if DTBT &lt;= 0). If DTBT_RESET_PERIOD</span>
<span id="L113">                                ! is negative, DTBT is set based only on information available at</span>
<span id="L114">                                ! initialization.  If 0, DTBT will be set every dynamics time step. Values</span>
<span id="L115">                                ! between 0 and DT are treated as 0.  The default is set by DT_THERM. This is</span>
<span id="L116">                                ! only used if SPLIT is true.</span>
<span id="L117">FIRST_DIRECTION = 0             ! default = 0</span>
<span id="L118">                                ! An integer that indicates which direction goes first in parts of the code that</span>
<span id="L119">                                ! use directionally split updates, with even numbers (or 0) used for x- first</span>
<span id="L120">                                ! and odd numbers used for y-first.</span>
<span id="L121">ALTERNATE_FIRST_DIRECTION = False !   [Boolean] default = False</span>
<span id="L122">                                ! If true, after every dynamic timestep alternate whether the x- or y- direction</span>
<span id="L123">                                ! updates occur first in directionally split parts of the calculation. If this</span>
<span id="L124">                                ! is true, FIRST_DIRECTION applies at the start of a new run or if the next</span>
<span id="L125">                                ! first direction can not be found in the restart file.</span>
<span id="L126">CHECK_BAD_SURFACE_VALS = False  !   [Boolean] default = False</span>
<span id="L127">                                ! If true, check the surface state for ridiculous values.</span>
<span id="L128">DEFAULT_ANSWER_DATE = 99991231  ! default = 99991231</span>
<span id="L129">                                ! This sets the default value for the various _ANSWER_DATE parameters.</span>
<span id="L130">SURFACE_ANSWER_DATE = 99991231  ! default = 99991231</span>
<span id="L131">                                ! The vintage of the expressions for the surface properties.  Values below</span>
<span id="L132">                                ! 20190101 recover the answers from the end of 2018, while higher values use</span>
<span id="L133">                                ! updated and more robust forms of the same expressions.</span>
<span id="L134">SAVE_INITIAL_CONDS = False      !   [Boolean] default = False</span>
<span id="L135">                                ! If true, write the initial conditions to a file given by IC_OUTPUT_FILE.</span>
<span id="L136">IC_OUTPUT_FILE = &quot;MOM_IC&quot;       ! default = &quot;MOM_IC&quot;</span>
<span id="L137">                                ! The file into which to write the initial conditions.</span>
<span id="L138">WRITE_GEOM = 1                  ! default = 1</span>
<span id="L139">                                ! If =0, never write the geometry and vertical grid files. If =1, write the</span>
<span id="L140">                                ! geometry and vertical grid files only for a new simulation. If =2, always</span>
<span id="L141">                                ! write the geometry and vertical grid files. Other values are invalid.</span>
<span id="L142">GEOM_FILE = &quot;ocean_geometry&quot;    ! default = &quot;ocean_geometry&quot;</span>
<span id="L143">                                ! The file into which to write the ocean geometry.</span>
<span id="L144">USE_DBCLIENT = False            !   [Boolean] default = False</span>
<span id="L145">                                ! If true, initialize a client to a remote database that can be used for online</span>
<span id="L146">                                ! analysis and machine-learning inference.</span>
<span id="L147">ICE_SHELF = False               !   [Boolean] default = False</span>
<span id="L148">                                ! If true, enables the ice shelf model.</span>
<span id="L149">USE_PARTICLES = False           !   [Boolean] default = False</span>
<span id="L150">                                ! If true, use the particles package.</span>
<span id="L151">ENSEMBLE_OCEAN = False          !   [Boolean] default = False</span>
<span id="L152">                                ! If False, The model is being run in serial mode as a single realization. If</span>
<span id="L153">                                ! True, The current model realization is part of a larger ensemble and at the</span>
<span id="L154">                                ! end of step MOM, we will perform a gather of the ensemble members for</span>
<span id="L155">                                ! statistical evaluation and/or data assimilation.</span>
<span id="L156">HOMOGENIZE_FORCINGS = False     !   [Boolean] default = False</span>
<span id="L157">                                ! If True, homogenize the forces and fluxes.</span>
<span id="L158"></span>
<span id="L159">! === module MOM_domains ===</span>
<span id="L160">REENTRANT_X = False             !   [Boolean] default = True</span>
<span id="L161">                                ! If true, the domain is zonally reentrant.</span>
<span id="L162">REENTRANT_Y = False             !   [Boolean] default = False</span>
<span id="L163">                                ! If true, the domain is meridionally reentrant.</span>
<span id="L164">TRIPOLAR_N = False              !   [Boolean] default = False</span>
<span id="L165">                                ! Use tripolar connectivity at the northern edge of the domain.  With</span>
<span id="L166">                                ! TRIPOLAR_N, NIGLOBAL must be even.</span>
<span id="L167">NIGLOBAL = 150                  !</span>
<span id="L168">                                ! The total number of thickness grid points in the x-direction in the physical</span>
<span id="L169">                                ! domain. With STATIC_MEMORY_ this is set in MOM_memory.h at compile time.</span>
<span id="L170">NJGLOBAL = 70                   !</span>
<span id="L171">                                ! The total number of thickness grid points in the y-direction in the physical</span>
<span id="L172">                                ! domain. With STATIC_MEMORY_ this is set in MOM_memory.h at compile time.</span>
<span id="L173">NIHALO = 4                      ! default = 4</span>
<span id="L174">                                ! The number of halo points on each side in the x-direction.  How this is set</span>
<span id="L175">                                ! varies with the calling component and static or dynamic memory configuration.</span>
<span id="L176">NJHALO = 4                      ! default = 4</span>
<span id="L177">                                ! The number of halo points on each side in the y-direction.  How this is set</span>
<span id="L178">                                ! varies with the calling component and static or dynamic memory configuration.</span>
<span id="L179"></span>
<span id="L180">! === module MOM_hor_index ===</span>
<span id="L181">! Sets the horizontal array index types.</span>
<span id="L182"></span>
<span id="L183">! === module MOM_grid ===</span>
<span id="L184">! Parameters providing information about the lateral grid.</span>
<span id="L185">REFERENCE_HEIGHT = 0.0          !   [m] default = 0.0</span>
<span id="L186">                                ! A reference value for geometric height fields, such as bathyT.</span>
<span id="L187"></span>
<span id="L188">! === module MOM_grid_init ===</span>
<span id="L189">GRID_CONFIG = &quot;cartesian&quot;       !</span>
<span id="L190">                                ! A character string that determines the method for defining the horizontal</span>
<span id="L191">                                ! grid.  Current options are:</span>
<span id="L192">                                !     mosaic - read the grid from a mosaic (supergrid)</span>
<span id="L193">                                !              file set by GRID_FILE.</span>
<span id="L194">                                !     cartesian - use a (flat) Cartesian grid.</span>
<span id="L195">                                !     spherical - use a simple spherical grid.</span>
<span id="L196">                                !     mercator - use a Mercator spherical grid.</span>
<span id="L197">AXIS_UNITS = &quot;k&quot;                ! default = &quot;degrees&quot;</span>
<span id="L198">                                ! The units for the Cartesian axes. Valid entries are:</span>
<span id="L199">                                !     degrees - degrees of latitude and longitude</span>
<span id="L200">                                !     m or meter(s) - meters</span>
<span id="L201">                                !     k or km or kilometer(s) - kilometers</span>
<span id="L202">SOUTHLAT = 0.0                  !   [km]</span>
<span id="L203">                                ! The southern latitude of the domain or the equivalent starting value for the</span>
<span id="L204">                                ! y-axis.</span>
<span id="L205">LENLAT = 700.0                  !   [km]</span>
<span id="L206">                                ! The latitudinal or y-direction length of the domain.</span>
<span id="L207">WESTLON = 0.0                   !   [km] default = 0.0</span>
<span id="L208">                                ! The western longitude of the domain or the equivalent starting value for the</span>
<span id="L209">                                ! x-axis.</span>
<span id="L210">LENLON = 1500.0                 !   [km]</span>
<span id="L211">                                ! The longitudinal or x-direction length of the domain.</span>
<span id="L212">RAD_EARTH = 6.378E+06           !   [m] default = 6.378E+06</span>
<span id="L213">                                ! The radius of the Earth.</span>
<span id="L214">READ_MEAN_SEA_LEVEL = False     !   [Boolean] default = False</span>
<span id="L215">                                ! If true, use a 2D map for time mean sea level, which is used to calculate time</span>
<span id="L216">                                ! mean ocean total thickness.</span>
<span id="L217">TOPO_CONFIG = &quot;DOME&quot;            !</span>
<span id="L218">                                ! This specifies how bathymetry is specified:</span>
<span id="L219">                                !     file - read bathymetric information from the file</span>
<span id="L220">                                !       specified by (TOPO_FILE).</span>
<span id="L221">                                !     flat - flat bottom set to MAXIMUM_DEPTH.</span>
<span id="L222">                                !     bowl - an analytically specified bowl-shaped basin</span>
<span id="L223">                                !       ranging between MAXIMUM_DEPTH and MINIMUM_DEPTH.</span>
<span id="L224">                                !     spoon - a similar shape to &#x27;bowl&#x27;, but with an vertical</span>
<span id="L225">                                !       wall at the southern face.</span>
<span id="L226">                                !     halfpipe - a zonally uniform channel with a half-sine</span>
<span id="L227">                                !       profile in the meridional direction.</span>
<span id="L228">                                !     bbuilder - build topography from list of functions.</span>
<span id="L229">                                !     benchmark - use the benchmark test case topography.</span>
<span id="L230">                                !     Neverworld - use the Neverworld test case topography.</span>
<span id="L231">                                !     DOME - use a slope and channel configuration for the</span>
<span id="L232">                                !       DOME sill-overflow test case.</span>
<span id="L233">                                !     ISOMIP - use a slope and channel configuration for the</span>
<span id="L234">                                !       ISOMIP test case.</span>
<span id="L235">                                !     DOME2D - use a shelf and slope configuration for the</span>
<span id="L236">                                !       DOME2D gravity current/overflow test case.</span>
<span id="L237">                                !     Kelvin - flat but with rotated land mask.</span>
<span id="L238">                                !     seamount - Gaussian bump for spontaneous motion test case.</span>
<span id="L239">                                !     dumbbell - Sloshing channel with reservoirs on both ends.</span>
<span id="L240">                                !     shelfwave - exponential slope for shelfwave test case.</span>
<span id="L241">                                !     Phillips - ACC-like idealized topography used in the Phillips config.</span>
<span id="L242">                                !     dense - Denmark Strait-like dense water formation and overflow.</span>
<span id="L243">                                !     USER - call a user modified routine.</span>
<span id="L244"></span>
<span id="L245">! === module DOME_initialize_topography ===</span>
<span id="L246">MINIMUM_DEPTH = 1.0             !   [m] default = 0.0</span>
<span id="L247">                                ! The minimum depth of the ocean.</span>
<span id="L248">DOME_TOPOG_SLOPE = 0.01         !   [nondim] default = 0.01</span>
<span id="L249">                                ! The slope of the bottom topography in the DOME configuration.</span>
<span id="L250">DOME_SHELF_DEPTH = 600.0        !   [m] default = 600.0</span>
<span id="L251">                                ! The bottom depth in the shelf inflow region in the DOME configuration.</span>
<span id="L252">DOME_SHELF_EDGE_LAT = 600.0     !   [km] default = 600.0</span>
<span id="L253">                                ! The latitude of the shelf edge in the DOME configuration.</span>
<span id="L254">DOME_INFLOW_LON = 1000.0        !   [km] default = 1000.0</span>
<span id="L255">                                ! The edge longitude of the DOME inflow.</span>
<span id="L256">DOME_INFLOW_WIDTH = 100.0       !   [km] default = 100.0</span>
<span id="L257">                                ! The longitudinal width of the DOME inflow channel.</span>
<span id="L258">MAXIMUM_DEPTH = 3600.0          !   [m]</span>
<span id="L259">                                ! The maximum depth of the ocean.</span>
<span id="L260"></span>
<span id="L261">! === module MOM_open_boundary ===</span>
<span id="L262">! Controls where open boundaries are located, what kind of boundary condition to impose, and what data to apply,</span>
<span id="L263">! if any.</span>
<span id="L264">OBC_NUMBER_OF_SEGMENTS = 1      ! default = 0</span>
<span id="L265">                                ! The number of open boundary segments.</span>
<span id="L266">OBC_VORTICITY_CONFIG = &quot;zero&quot;   ! default = &quot;freeslip&quot;</span>
<span id="L267">                                ! Configuration for relative vorticity in momentum advection at open boundaries.</span>
<span id="L268">                                ! Options are:</span>
<span id="L269">                                !     none      - No adjustment.</span>
<span id="L270">                                !     zero      - Sets relative vorticity to zero.</span>
<span id="L271">                                !     freeslip  - Sets the normal gradient of tangential velocity to zero.</span>
<span id="L272">                                !     computed  - Computes the normal gradient of tangential velocity using</span>
<span id="L273">                                !                 external values of tangential velocity.</span>
<span id="L274">                                !     specified - Uses the external values of the normal gradient of</span>
<span id="L275">                                !                 tangential velocity.</span>
<span id="L276">OBC_STRAIN_CONFIG = &quot;zero&quot;      ! default = &quot;freeslip&quot;</span>
<span id="L277">                                ! Configuration for strain in horizontal viscosity at open boundaries.  Options</span>
<span id="L278">                                ! are:</span>
<span id="L279">                                !     none      - No adjustment.</span>
<span id="L280">                                !     zero      - Sets strain to zero.</span>
<span id="L281">                                !     freeslip  - Sets the normal gradient of tangential velocity to zero.</span>
<span id="L282">                                !     computed  - Computes the normal gradient of tangential velocity using</span>
<span id="L283">                                !                 external values of tangential velocity.</span>
<span id="L284">                                !     specified - Uses the external values of the normal gradient of</span>
<span id="L285">                                !                 tangential velocity.</span>
<span id="L286">OBC_ZERO_BIHARMONIC = False     !   [Boolean] default = False</span>
<span id="L287">                                ! If true, zeros the Laplacian of flow on open boundaries in the biharmonic</span>
<span id="L288">                                ! viscosity term.</span>
<span id="L289">MASK_OUTSIDE_OBCS = False       !   [Boolean] default = False</span>
<span id="L290">                                ! If true, set the areas outside open boundaries to be land.</span>
<span id="L291">RAMP_OBCS = False               !   [Boolean] default = False</span>
<span id="L292">                                ! If true, ramps from zero to the external values over time, with a ramping</span>
<span id="L293">                                ! timescale given by RAMP_TIMESCALE. Ramping SSH only so far.</span>
<span id="L294">OBC_RAMP_TIMESCALE = 1.0        !   [days] default = 1.0</span>
<span id="L295">                                ! If RAMP_OBCS is true, this sets the ramping timescale.</span>
<span id="L296">OBC_TIDE_N_CONSTITUENTS = 0     ! default = 0</span>
<span id="L297">                                ! Number of tidal constituents being added to the open boundary.</span>
<span id="L298">EXTERIOR_OBC_BUG = True         !   [Boolean] default = True</span>
<span id="L299">                                ! If true, recover a bug in barotropic solver and other routines when boundary</span>
<span id="L300">                                ! contitions interior to the domain are used.</span>
<span id="L301">OBC_HOR_INDEXING_BUG = True     !   [Boolean] default = True</span>
<span id="L302">                                ! If true, recover set of a horizontal indexing bugs in the OBC code.</span>
<span id="L303">OBC_TEMP_SALT_NEEDED_BUG = True !   [Boolean] default = True</span>
<span id="L304">                                ! If true, recover a bug that OBC temperature and salinity can be ignored even</span>
<span id="L305">                                ! if they are registered tracers in the rest of the model.</span>
<span id="L306">IGNORE_DT_OBC_SEG_UPDATE_OBGC = False !   [Boolean] default = False</span>
<span id="L307">                                ! If true, DT_OBC_SEG_UPDATE_OBGC is ignored and all OBC segment tracer data</span>
<span id="L308">                                ! (T/S and BGC) is updated every tracer advection step.  If false, T/S is</span>
<span id="L309">                                ! updated every dynamic step, which is unnecessary, while BGC follows its own</span>
<span id="L310">                                ! update schedule, which may not reproduce across restarts. Once</span>
<span id="L311">                                ! DT_OBC_SEG_UPDATE_OBGC is deprecated, only the &#x27;true&#x27; path will be needed.</span>
<span id="L312">OBC_TRACER_DZ_BUG = True        !   [Boolean] default = True</span>
<span id="L313">                                ! If true, recover a bug that OBC tracer segment data is read without</span>
<span id="L314">                                ! recomputing segment layer thicknesses from the current layer thicknesses and</span>
<span id="L315">                                ! thermodynamic state.</span>
<span id="L316">OBC_SEGMENT_001 = &quot;J=N,I=110:100,SIMPLE&quot; !</span>
<span id="L317">                                ! Documentation needs to be dynamic?????</span>
<span id="L318">OBC_REMAPPING_SCHEME = &quot;PLM&quot;    ! default = &quot;PLM&quot;</span>
<span id="L319">                                ! This sets the reconstruction scheme used for OBC vertical remapping for all</span>
<span id="L320">                                ! variables. It can be one of the following schemes:</span>
<span id="L321">                                ! PCM         (1st-order accurate)</span>
<span id="L322">                                ! PLM         (2nd-order accurate)</span>
<span id="L323">                                ! PLM_HYBGEN  (2nd-order accurate)</span>
<span id="L324">                                ! PPM_H4      (3rd-order accurate)</span>
<span id="L325">                                ! PPM_IH4     (3rd-order accurate)</span>
<span id="L326">                                ! PPM_HYBGEN  (3rd-order accurate)</span>
<span id="L327">                                ! WENO_HYBGEN (3rd-order accurate)</span>
<span id="L328">                                ! PQM_IH4IH3  (4th-order accurate)</span>
<span id="L329">                                ! PQM_IH6IH5  (5th-order accurate)</span>
<span id="L330">BRUSHCUTTER_MODE = False        !   [Boolean] default = False</span>
<span id="L331">                                ! If true, read external OBC data on the supergrid.</span>
<span id="L332">REMAPPING_ANSWER_DATE = 99991231 ! default = 99991231</span>
<span id="L333">                                ! The vintage of the expressions and order of arithmetic to use for remapping.</span>
<span id="L334">                                ! Values below 20190101 result in the use of older, less accurate expressions</span>
<span id="L335">                                ! that were in use at the end of 2018.  Higher values result in the use of more</span>
<span id="L336">                                ! robust and accurate forms of mathematically equivalent expressions.</span>
<span id="L337">OBC_REMAPPING_USE_OM4_SUBCELLS = True !   [Boolean] default = True</span>
<span id="L338">                                ! If true, use the OM4 remapping-via-subcells algorithm for neutral diffusion.</span>
<span id="L339">                                ! See REMAPPING_USE_OM4_SUBCELLS for more details. We recommend setting this</span>
<span id="L340">                                ! option to false.</span>
<span id="L341">OBC_PROJECTION_BUG = True       !   [Boolean] default = True</span>
<span id="L342">                                ! If false, use only interior ocean points at OBCs to specify several</span>
<span id="L343">                                ! calculations at OBC points, and it avoids applying a land mask at the bay-like</span>
<span id="L344">                                ! intersection of orthogonal OBC segments.  Otherwise the calculation of terms</span>
<span id="L345">                                ! like the potential vorticity used in the barotropic solver relies on</span>
<span id="L346">                                ! bathymetry or other fields being projected outward across OBCs.  This option</span>
<span id="L347">                                ! changes answers for some configurations that use OBCs.</span>
<span id="L348">MASKING_DEPTH = -9999.0         !   [m] default = -9999.0</span>
<span id="L349">                                ! The depth below which to mask points as land points, for which all fluxes are</span>
<span id="L350">                                ! zeroed out. MASKING_DEPTH is ignored if it has the special default value.</span>
<span id="L351"></span>
<span id="L352">! === module MOM_fixed_initialization ===</span>
<span id="L353">CHANNEL_CONFIG = &quot;none&quot;         ! default = &quot;none&quot;</span>
<span id="L354">                                ! A parameter that determines which set of channels are</span>
<span id="L355">                                ! restricted to specific  widths.  Options are:</span>
<span id="L356">                                !     none - All channels have the grid width.</span>
<span id="L357">                                !     global_1deg - Sets 16 specific channels appropriate</span>
<span id="L358">                                !       for a 1-degree model, as used in CM2G.</span>
<span id="L359">                                !     list - Read the channel locations and widths from a</span>
<span id="L360">                                !       text file, like MOM_channel_list in the MOM_SIS</span>
<span id="L361">                                !       test case.</span>
<span id="L362">                                !     file - Read open face widths everywhere from a</span>
<span id="L363">                                !       NetCDF file on the model grid.</span>
<span id="L364">SUBGRID_TOPO_AT_VEL = False     !   [Boolean] default = False</span>
<span id="L365">                                ! If true, use variables from TOPO_AT_VEL_FILE as parameters for porous barrier.</span>
<span id="L366">ROTATION = &quot;beta&quot;               ! default = &quot;2omegasinlat&quot;</span>
<span id="L367">                                ! This specifies how the Coriolis parameter is specified:</span>
<span id="L368">                                !     2omegasinlat - Use twice the planetary rotation rate</span>
<span id="L369">                                !       times the sine of latitude.</span>
<span id="L370">                                !     betaplane - Use a beta-plane or f-plane.</span>
<span id="L371">                                !     USER - call a user modified routine.</span>
<span id="L372">F_0 = 1.0E-04                   !   [s-1] default = 0.0</span>
<span id="L373">                                ! The reference value of the Coriolis parameter with the betaplane option.</span>
<span id="L374">BETA = 0.0                      !   [m-1 s-1] default = 0.0</span>
<span id="L375">                                ! The northward gradient of the Coriolis parameter with the betaplane option.</span>
<span id="L376">BETA_LAT_REF = 0.0              !   [kilometers] default = 0.0</span>
<span id="L377">                                ! The reference latitude (origin) of the beta-plane</span>
<span id="L378">GRID_ROTATION_ANGLE_BUGS = False !   [Boolean] default = False</span>
<span id="L379">                                ! If true, use an older algorithm to calculate the sine and cosines needed</span>
<span id="L380">                                ! rotate between grid-oriented directions and true north and east.  Differences</span>
<span id="L381">                                ! arise at the tripolar fold.</span>
<span id="L382">DT_OBC_SEG_UPDATE_OBGC = 1200.0 !   [s] default = 1200.0</span>
<span id="L383">                                ! The time between OBC segment data updates for OBGC tracers.  This must be an</span>
<span id="L384">                                ! integer multiple of DT and DT_THERM.  The default is set to DT.</span>
<span id="L385">OBC_BGC_TIME_REF_BUG = True     !   [Boolean] default = True</span>
<span id="L386">                                ! If true, recover a bug that the BGC OBC segment update schedule is referenced</span>
<span id="L387">                                ! to the start of the current run rather than the overall start time, which can</span>
<span id="L388">                                ! lead to restart reproducibility failures.</span>
<span id="L389"></span>
<span id="L390">! === module MOM_verticalGrid ===</span>
<span id="L391">! Parameters providing information about the vertical grid.</span>
<span id="L392">G_EARTH = 9.8                   !   [m s-2] default = 9.8</span>
<span id="L393">                                ! The gravitational acceleration of the Earth.</span>
<span id="L394">RHO_0 = 1031.0                  !   [kg m-3] default = 1035.0</span>
<span id="L395">                                ! The mean ocean density used with BOUSSINESQ true to calculate accelerations</span>
<span id="L396">                                ! and the mass for conservation properties, or with BOUSSINESQ false to convert</span>
<span id="L397">                                ! some parameters from vertical units of m to kg m-2.</span>
<span id="L398">BOUSSINESQ = True               !   [Boolean] default = True</span>
<span id="L399">                                ! If true, make the Boussinesq approximation.</span>
<span id="L400">ANGSTROM = 1.0E-10              !   [m] default = 1.0E-10</span>
<span id="L401">                                ! The minimum layer thickness, usually one-Angstrom.</span>
<span id="L402">H_TO_M = 1.0                    !   [m H-1] default = 1.0</span>
<span id="L403">                                ! A constant that translates the model&#x27;s internal units of thickness into m.</span>
<span id="L404">NK = 25                         !   [nondim]</span>
<span id="L405">                                ! The number of model layers.</span>
<span id="L406"></span>
<span id="L407">! === module MOM_tracer_registry ===</span>
<span id="L408"></span>
<span id="L409">! === module MOM_restart ===</span>
<span id="L410">PARALLEL_RESTARTFILES = False   !   [Boolean] default = False</span>
<span id="L411">                                ! If true, the IO layout is used to group processors that write to the same</span>
<span id="L412">                                ! restart file or each processor writes its own (numbered) restart file. If</span>
<span id="L413">                                ! false, a single restart file is generated combining output from all PEs.</span>
<span id="L414">RESTARTFILE = &quot;MOM.res&quot;         ! default = &quot;MOM.res&quot;</span>
<span id="L415">                                ! The name-root of the restart file.</span>
<span id="L416">MAX_FIELDS = 100                ! default = 100</span>
<span id="L417">                                ! The maximum number of restart fields that can be used.</span>
<span id="L418">RESTART_CHECKSUMS_REQUIRED = True !   [Boolean] default = True</span>
<span id="L419">                                ! If true, require the restart checksums to match and error out otherwise. Users</span>
<span id="L420">                                ! may want to avoid this comparison if for example the restarts are made from a</span>
<span id="L421">                                ! run with a different mask_table than the current run, in which case the</span>
<span id="L422">                                ! checksums will not match and cause crash.</span>
<span id="L423">ENSEMBLE_APPENDIX_PREFIX = &quot;&quot;   ! default = &quot;&quot;</span>
<span id="L424">                                ! If set to a non-empty string, this value specifies the substring after which</span>
<span id="L425">                                ! the ensemble appendix is inserted in restart, initial conditions, and ocean</span>
<span id="L426">                                ! geometry file names. If the specified substring is not found in any of those</span>
<span id="L427">                                ! output file names, the model terminates with an error.</span>
<span id="L428">RESTART_SYMMETRIC_CHECKSUMS = False !   [Boolean] default = False</span>
<span id="L429">                                ! If true, do the restart checksums on all the edge points for a non-reentrant</span>
<span id="L430">                                ! grid.  This requires that SYMMETRIC_MEMORY_ is defined at compile time.</span>
<span id="L431">RESTART_STAGGERED_CHECKSUMS_BUG = True !   [Boolean] default = True</span>
<span id="L432">                                ! If true, recover a bug in which the restart checksums of fields at velocity or</span>
<span id="L433">                                ! corner points are calculated over a range that is shifted one point to the</span>
<span id="L434">                                ! west or south with symmetric memory.  Setting this to false changes the</span>
<span id="L435">                                ! checksums written into the restart files, so restarts written with it true</span>
<span id="L436">                                ! will fail their checksum test unless RESTART_CHECKSUMS_REQUIRED is also false.</span>
<span id="L437">RESTART_UNSIGNED_ZEROS = False  !   [Boolean] default = False</span>
<span id="L438">                                ! If true, convert any negative zeros that would be written to the restart file</span>
<span id="L439">                                ! into ordinary unsigned zeros.  This does not change answers, but it can be</span>
<span id="L440">                                ! helpful in comparing restart files after grid rotation, for example.</span>
<span id="L441">USE_FILTER = False              !   [Boolean] default = False</span>
<span id="L442">                                ! If true, use streaming band-pass filters to detect the instantaneous tidal</span>
<span id="L443">                                ! signals in the simulation.</span>
<span id="L444"></span>
<span id="L445">! === module MOM_tracer_flow_control ===</span>
<span id="L446">USE_USER_TRACER_EXAMPLE = False !   [Boolean] default = False</span>
<span id="L447">                                ! If true, use the USER_tracer_example tracer package.</span>
<span id="L448">USE_DOME_TRACER = True          !   [Boolean] default = False</span>
<span id="L449">                                ! If true, use the DOME_tracer tracer package.</span>
<span id="L450">USE_ISOMIP_TRACER = False       !   [Boolean] default = False</span>
<span id="L451">                                ! If true, use the ISOMIP_tracer tracer package.</span>
<span id="L452">USE_RGC_TRACER = False          !   [Boolean] default = False</span>
<span id="L453">                                ! If true, use the RGC_tracer tracer package.</span>
<span id="L454">USE_IDEAL_AGE_TRACER = False    !   [Boolean] default = False</span>
<span id="L455">                                ! If true, use the ideal_age_example tracer package.</span>
<span id="L456">USE_MARBL_TRACERS = False       !   [Boolean] default = False</span>
<span id="L457">                                ! If true, use the MARBL tracer package.</span>
<span id="L458">USE_REGIONAL_DYES = False       !   [Boolean] default = False</span>
<span id="L459">                                ! If true, use the regional_dyes tracer package.</span>
<span id="L460">USE_FILE_DYES = False           !   [Boolean] default = False</span>
<span id="L461">                                ! If true, use the file dyes tracer package.</span>
<span id="L462">USE_OIL_TRACER = False          !   [Boolean] default = False</span>
<span id="L463">                                ! If true, use the oil_tracer tracer package.</span>
<span id="L464">USE_ADVECTION_TEST_TRACER = False !   [Boolean] default = False</span>
<span id="L465">                                ! If true, use the advection_test_tracer tracer package.</span>
<span id="L466">USE_OCMIP2_CFC = False          !   [Boolean] default = False</span>
<span id="L467">                                ! If true, use the MOM_OCMIP2_CFC tracer package.</span>
<span id="L468">USE_CFC_CAP = False             !   [Boolean] default = False</span>
<span id="L469">                                ! If true, use the MOM_CFC_cap tracer package.</span>
<span id="L470">USE_generic_tracer = False      !   [Boolean] default = False</span>
<span id="L471">                                ! If true, use the MOM_generic_tracer packages.</span>
<span id="L472">USE_PSEUDO_SALT_TRACER = False  !   [Boolean] default = False</span>
<span id="L473">                                ! If true, use the pseudo salt tracer, typically run as a diagnostic.</span>
<span id="L474">USE_BOUNDARY_IMPULSE_TRACER = False !   [Boolean] default = False</span>
<span id="L475">                                ! If true, use the boundary impulse tracer.</span>
<span id="L476">USE_DYED_OBC_TRACER = False     !   [Boolean] default = False</span>
<span id="L477">                                ! If true, use the dyed_obc_tracer tracer package.</span>
<span id="L478">USE_NW2_TRACERS = False         !   [Boolean] default = False</span>
<span id="L479">                                ! If true, use the NeverWorld2 tracers.</span>
<span id="L480"></span>
<span id="L481">! === module DOME_tracer ===</span>
<span id="L482">DOME_TRACER_IC_FILE = &quot;&quot;        ! default = &quot;&quot;</span>
<span id="L483">                                ! The name of a file from which to read the initial conditions for the DOME</span>
<span id="L484">                                ! tracers, or blank to initialize them internally.</span>
<span id="L485">DOME_TRACER_STRIPE_WIDTH = 50.0 !   [km] default = 50.0</span>
<span id="L486">                                ! The meridional width of the vertical stripes in the initial condition for the</span>
<span id="L487">                                ! DOME tracers.</span>
<span id="L488">DOME_TRACER_STRIPE_LAT = 350.0  !   [km] default = 350.0</span>
<span id="L489">                                ! The southern latitude of the first vertical stripe in the initial condition</span>
<span id="L490">                                ! for the DOME tracers.</span>
<span id="L491">DOME_TRACER_SHEET_SPACING = 600.0 !   [m] default = 600.0</span>
<span id="L492">                                ! The vertical spacing between successive horizontal sheets of tracer in the</span>
<span id="L493">                                ! initial conditions for the DOME tracers, and twice the thickness of these</span>
<span id="L494">                                ! tracer sheets.</span>
<span id="L495">SPONGE = True                   !   [Boolean] default = False</span>
<span id="L496">                                ! If true, sponges may be applied anywhere in the domain. The exact location and</span>
<span id="L497">                                ! properties of those sponges are specified from MOM_initialization.F90.</span>
<span id="L498"></span>
<span id="L499">! === module MOM_boundary_update ===</span>
<span id="L500">OBC_VALUE_UPDATE_BUG = True     !   [Boolean] default = True</span>
<span id="L501">                                ! If true, recover a bug that OBC segment data does not update if all segments</span>
<span id="L502">                                ! use &#x27;value&#x27; and none uses &#x27;file&#x27;.</span>
<span id="L503">USE_FILE_OBC = False            !   [Boolean] default = False</span>
<span id="L504">                                ! If true, use external files for the open boundary.</span>
<span id="L505">USE_TIDAL_BAY_OBC = False       !   [Boolean] default = False</span>
<span id="L506">                                ! If true, use the tidal_bay open boundary.</span>
<span id="L507">USE_KELVIN_WAVE_OBC = False     !   [Boolean] default = False</span>
<span id="L508">                                ! If true, use the Kelvin wave open boundary.</span>
<span id="L509">USE_SHELFWAVE_OBC = False       !   [Boolean] default = False</span>
<span id="L510">                                ! If true, use the shelfwave open boundary.</span>
<span id="L511">USE_DYED_CHANNEL_OBC = False    !   [Boolean] default = False</span>
<span id="L512">                                ! If true, use the dyed channel open boundary.</span>
<span id="L513"></span>
<span id="L514">! === module MOM_coord_initialization ===</span>
<span id="L515">COORD_CONFIG = &quot;layer_ref&quot;      ! default = &quot;none&quot;</span>
<span id="L516">                                ! This specifies how layers are to be defined:</span>
<span id="L517">                                !     ALE or none - used to avoid defining layers in ALE mode</span>
<span id="L518">                                !     file - read coordinate information from the file</span>
<span id="L519">                                !       specified by (COORD_FILE).</span>
<span id="L520">                                !     BFB - Custom coords for buoyancy-forced basin case</span>
<span id="L521">                                !       based on SST_S, T_BOT and DRHO_DT.</span>
<span id="L522">                                !     linear - linear based on interfaces not layers</span>
<span id="L523">                                !     layer_ref - linear based on layer densities</span>
<span id="L524">                                !     ts_ref - use reference temperature and salinity</span>
<span id="L525">                                !     ts_range - use range of temperature and salinity</span>
<span id="L526">                                !       (T_REF and S_REF) to determine surface density</span>
<span id="L527">                                !       and GINT calculate internal densities.</span>
<span id="L528">                                !     gprime - use reference density (RHO_0) for surface</span>
<span id="L529">                                !       density and GINT calculate internal densities.</span>
<span id="L530">                                !     ts_profile - use temperature and salinity profiles</span>
<span id="L531">                                !       (read from COORD_FILE) to set layer densities.</span>
<span id="L532">                                !     USER - call a user modified routine.</span>
<span id="L533">GFS = 9.8                       !   [m s-2] default = 9.8</span>
<span id="L534">                                ! The reduced gravity at the free surface.</span>
<span id="L535">LIGHTEST_DENSITY = 1030.0       !   [kg m-3] default = 1031.0</span>
<span id="L536">                                ! The reference potential density used for layer 1.</span>
<span id="L537">DENSITY_RANGE = 2.0             !   [kg m-3] default = 2.0</span>
<span id="L538">                                ! The range of reference potential densities in the layers.</span>
<span id="L539"></span>
<span id="L540">! === module MOM_state_initialization ===</span>
<span id="L541">INPUTDIR = &quot;INPUT&quot;              ! default = &quot;.&quot;</span>
<span id="L542">                                ! The directory in which input files are found.</span>
<span id="L543">FATAL_INCONSISTENT_RESTART_TIME = False !   [Boolean] default = False</span>
<span id="L544">                                ! If true and a time_in value is provided to MOM_initialize_state, verify that</span>
<span id="L545">                                ! the time read from a restart file is the same as time_in, and issue a fatal</span>
<span id="L546">                                ! error if it is not.  Otherwise, simply set the time to time_in if present.</span>
<span id="L547">INIT_LAYERS_FROM_Z_FILE = False !   [Boolean] default = False</span>
<span id="L548">                                ! If true, initialize the layer thicknesses, temperatures, and salinities from a</span>
<span id="L549">                                ! Z-space file on a latitude-longitude grid.</span>
<span id="L550">THICKNESS_CONFIG = &quot;DOME&quot;       ! default = &quot;uniform&quot;</span>
<span id="L551">                                ! A string that determines how the initial layer thicknesses are specified for a</span>
<span id="L552">                                ! new run:</span>
<span id="L553">                                !     file - read interface heights from the file specified</span>
<span id="L554">                                !       by (THICKNESS_FILE).</span>
<span id="L555">                                !     thickness_file - read thicknesses from the file specified</span>
<span id="L556">                                !       by (THICKNESS_FILE).</span>
<span id="L557">                                !     mass_file - read thicknesses in units of mass per unit area from the file</span>
<span id="L558">                                !       specified by (THICKNESS_FILE).</span>
<span id="L559">                                !     coord - determined by ALE coordinate.</span>
<span id="L560">                                !     uniform - uniform thickness layers evenly distributed</span>
<span id="L561">                                !       between the surface and MAXIMUM_DEPTH.</span>
<span id="L562">                                !     list - read a list of positive interface depths.</span>
<span id="L563">                                !     param - use thicknesses from parameter THICKNESS_INIT_VALUES.</span>
<span id="L564">                                !     DOME - use a slope and channel configuration for the</span>
<span id="L565">                                !       DOME sill-overflow test case.</span>
<span id="L566">                                !     ISOMIP - use a configuration for the</span>
<span id="L567">                                !       ISOMIP test case.</span>
<span id="L568">                                !     benchmark - use the benchmark test case thicknesses.</span>
<span id="L569">                                !     Neverworld - use the Neverworld test case thicknesses.</span>
<span id="L570">                                !     search - search a density profile for the interface</span>
<span id="L571">                                !       densities. This is not yet implemented.</span>
<span id="L572">                                !     circle_obcs - the circle_obcs test case is used.</span>
<span id="L573">                                !     DOME2D - 2D version of DOME initialization.</span>
<span id="L574">                                !     adjustment2d - 2D lock exchange thickness ICs.</span>
<span id="L575">                                !     sloshing - sloshing gravity thickness ICs.</span>
<span id="L576">                                !     seamount - no motion test with seamount ICs.</span>
<span id="L577">                                !     dumbbell - sloshing channel ICs.</span>
<span id="L578">                                !     soliton - Equatorial Rossby soliton.</span>
<span id="L579">                                !     rossby_front - a mixed layer front in thermal wind balance.</span>
<span id="L580">                                !     USER - call a user modified routine.</span>
<span id="L581">DEPRESS_INITIAL_SURFACE = False !   [Boolean] default = False</span>
<span id="L582">                                ! If true,  depress the initial surface to avoid huge tsunamis when a large</span>
<span id="L583">                                ! surface pressure is applied.</span>
<span id="L584">TRIM_IC_FOR_P_SURF = False      !   [Boolean] default = False</span>
<span id="L585">                                ! If true, cuts way the top of the column for initial conditions at the depth</span>
<span id="L586">                                ! where the hydrostatic pressure matches the imposed surface pressure which is</span>
<span id="L587">                                ! read from file.</span>
<span id="L588">VELOCITY_CONFIG = &quot;zero&quot;        ! default = &quot;zero&quot;</span>
<span id="L589">                                ! A string that determines how the initial velocities are specified for a new</span>
<span id="L590">                                ! run:</span>
<span id="L591">                                !     file - read velocities from the file specified</span>
<span id="L592">                                !       by (VELOCITY_FILE).</span>
<span id="L593">                                !     zero - the fluid is initially at rest.</span>
<span id="L594">                                !     uniform - the flow is uniform (determined by</span>
<span id="L595">                                !       parameters INITIAL_U_CONST and INITIAL_V_CONST).</span>
<span id="L596">                                !     rossby_front - a mixed layer front in thermal wind balance.</span>
<span id="L597">                                !     soliton - Equatorial Rossby soliton.</span>
<span id="L598">                                !     USER - call a user modified routine.</span>
<span id="L599">ODA_INCUPD = False              !   [Boolean] default = False</span>
<span id="L600">                                ! If true, oda incremental updates will be applied everywhere in the domain.</span>
<span id="L601">SPONGE_CONFIG = &quot;DOME&quot;          ! default = &quot;file&quot;</span>
<span id="L602">                                ! A string that sets how the sponges are configured:</span>
<span id="L603">                                !     file - read sponge properties from the file</span>
<span id="L604">                                !       specified by (SPONGE_FILE).</span>
<span id="L605">                                !     ISOMIP - apply ale sponge in the ISOMIP case</span>
<span id="L606">                                !     RGC - apply sponge in the rotating_gravity_current case</span>
<span id="L607">                                !     DOME - use a slope and channel configuration for the</span>
<span id="L608">                                !       DOME sill-overflow test case.</span>
<span id="L609">                                !     BFB - Sponge at the southern boundary of the domain</span>
<span id="L610">                                !       for buoyancy-forced basin case.</span>
<span id="L611">                                !     USER - call a user modified routine.</span>
<span id="L612">DOME_SPONGE_DAMP_RATE = 10.0    !   [day-1] default = 10.0</span>
<span id="L613">                                ! The largest damping rate in the DOME sponges.</span>
<span id="L614">DOME_SPONGE_WIDTH = 200.0       !   [km] default = 200.0</span>
<span id="L615">                                ! The width of the DOME sponges.</span>
<span id="L616">!Total sponge columns = 2400    !</span>
<span id="L617">                                ! The total number of columns where sponges are applied.</span>
<span id="L618">OBC_TS_RESERVOIR_INIT_BUG = True !   [Boolean] default = True</span>
<span id="L619">                                ! If true, set the OBC temperature and salinity reservoirs at the startup of a</span>
<span id="L620">                                ! new run from initial values that are set before remapping.</span>
<span id="L621">OBC_RESERVOIR_INIT_BUG = True   !   [Boolean] default = True</span>
<span id="L622">                                ! If true, set the OBC tracer reservoirs at the startup of a new run from the</span>
<span id="L623">                                ! interior tracer concentrations regardless of properties that may be explicitly</span>
<span id="L624">                                ! specified for the reservoir concentrations.</span>
<span id="L625">OBC_USER_CONFIG = &quot;DOME&quot;        ! default = &quot;none&quot;</span>
<span id="L626">                                ! A string that sets how the user code is invoked to set open boundary data:</span>
<span id="L627">                                !    DOME - specified inflow on northern boundary</span>
<span id="L628">                                !    dyed_channel - supercritical with dye on the inflow boundary</span>
<span id="L629">                                !    dyed_obcs - circle_obcs with dyes on the open boundaries</span>
<span id="L630">                                !    Kelvin - barotropic Kelvin wave forcing on the western boundary</span>
<span id="L631">                                !    shelfwave - Flather with shelf wave forcing on western boundary</span>
<span id="L632">                                !    supercritical - now only needed here for the allocations</span>
<span id="L633">                                !    tidal_bay - Flather with tidal forcing on eastern boundary</span>
<span id="L634">                                !    USER - user specified</span>
<span id="L635">DOME_INFLOW_THICKNESS = 300.0   !   [m] default = 300.0</span>
<span id="L636">                                ! The thickness of the dense DOME inflow at the inner edge.</span>
<span id="L637">DOME_INFLOW_RI_TRANS = 0.3333333333333333 !   [nondim] default = 0.3333333333333333</span>
<span id="L638">                                ! The shear Richardson number in the transition region of the specified DOME</span>
<span id="L639">                                ! inflow shear profile.</span>
<span id="L640">DOME_INFLOW_F = 1.0E-04         !   [s-1] default = 1.0E-04</span>
<span id="L641">                                ! The value of the Coriolis parameter that is used to determine the DOME inflow</span>
<span id="L642">                                ! properties.</span>
<span id="L643"></span>
<span id="L644">! === module MOM_diag_mediator ===</span>
<span id="L645">NUM_DIAG_COORDS = 1             ! default = 1</span>
<span id="L646">                                ! The number of diagnostic vertical coordinates to use. For each coordinate, an</span>
<span id="L647">                                ! entry in DIAG_COORDS must be provided.</span>
<span id="L648">DIAG_REMAPPING_USE_OM4_SUBCELLS = True !   [Boolean] default = True</span>
<span id="L649">                                ! If true, use the OM4 remapping-via-subcells algorithm for diagnostics. See</span>
<span id="L650">                                ! REMAPPING_USE_OM4_SUBCELLS for details. We recommend setting this option to</span>
<span id="L651">                                ! false.</span>
<span id="L652">USE_INDEX_DIAGNOSTIC_AXES = False !   [Boolean] default = False</span>
<span id="L653">                                ! If true, use a grid index coordinate convention for diagnostic axes.</span>
<span id="L654">SYMMETRIC_DOWNSAMPLE_SUMS = False !   [Boolean] default = False</span>
<span id="L655">                                ! If true, use rotationally symmetric sums when downsampling diagnostics.</span>
<span id="L656">DIAG_COORDS = &quot;z Z ZSTAR&quot;       ! default = &quot;z Z ZSTAR&quot;</span>
<span id="L657">                                ! A list of string tuples associating diag_table modules to a coordinate</span>
<span id="L658">                                ! definition used for diagnostics. Each string is of the form &quot;MODULE_SUFFIX</span>
<span id="L659">                                ! PARAMETER_SUFFIX COORDINATE_NAME&quot;.</span>
<span id="L660">DIAG_MISVAL = 1.0E+20           !   [various] default = 1.0E+20</span>
<span id="L661">                                ! Set the default missing value to use for diagnostics.</span>
<span id="L662">DIAG_AS_CHKSUM = False          !   [Boolean] default = False</span>
<span id="L663">                                ! Instead of writing diagnostics to the diag manager, write a text file</span>
<span id="L664">                                ! containing the checksum (bitcount) of the array.</span>
<span id="L665">NUM_DIAG_DOWNSAMP_LEV = 0       ! default = 0</span>
<span id="L666">                                ! The number of diagnostic downsample levels to use. For each level, an entry in</span>
<span id="L667">                                ! DIAG_DOWNSAMP_LEV must be provided.</span>
<span id="L668">AVAILABLE_DIAGS_FILE = &quot;available_diags.000000&quot; ! default = &quot;available_diags.000000&quot;</span>
<span id="L669">                                ! A file into which to write a list of all available ocean diagnostics that can</span>
<span id="L670">                                ! be included in a diag_table.</span>
<span id="L671">DIAG_COORD_DEF_Z = &quot;WOA09&quot;      ! default = &quot;WOA09&quot;</span>
<span id="L672">                                ! Determines how to specify the coordinate resolution. Valid options are:</span>
<span id="L673">                                !  PARAM       - use the vector-parameter DIAG_COORD_RES_Z</span>
<span id="L674">                                !  UNIFORM[:N] - uniformly distributed</span>
<span id="L675">                                !  FILE:string - read from a file. The string specifies</span>
<span id="L676">                                !                the filename and variable name, separated</span>
<span id="L677">                                !                by a comma or space, e.g. FILE:lev.nc,dz</span>
<span id="L678">                                !                or FILE:lev.nc,interfaces=zw</span>
<span id="L679">                                !  WOA09[:N]   - the WOA09 vertical grid (approximately)</span>
<span id="L680">                                !  WOA09INT[:N] - layers spanned by the WOA09 depths</span>
<span id="L681">                                !  WOA23INT[:N] - layers spanned by the WOA23 depths</span>
<span id="L682">                                !  FNC1:string - FNC1:dz_min,H_total,power,precision</span>
<span id="L683">                                !  HYBRID:string - read from a file. The string specifies</span>
<span id="L684">                                !                the filename and two variable names, separated</span>
<span id="L685">                                !                by a comma or space, for sigma-2 and dz.</span>
<span id="L686">                                !                e.g. HYBRID:vgrid.nc,sigma2,dz</span>
<span id="L687">                                !  HYBRID_3D:string - read from a file. The string specifies</span>
<span id="L688">                                !                the filename and two 3D variable names, separated</span>
<span id="L689">                                !                by a comma or space, for sigma-2 and dz. The</span>
<span id="L690">                                !                latter can be FNC1:string which is used everywhere.</span>
<span id="L691">                                !                e.g. HYBRID_3D:vgrid.nc,sigma2,dz</span>
<span id="L692">                                !  HYBRID_MAP:string - read from a file. The string specifies</span>
<span id="L693">                                !                the filename and three variable names, separated</span>
<span id="L694">                                !                by a comma or space, for map, sigma-2 and dz.</span>
<span id="L695">                                !                Map is a spatial index array with, maxval(map)=N,</span>
<span id="L696">                                !                and the others are 2D arrays containing N profiles.</span>
<span id="L697">                                !                Map typically contains integer values, but it can</span>
<span id="L698">                                !                contain real values, I+w, which imply using</span>
<span id="L699">                                !                the weighted sum of profiles I and I+1.</span>
<span id="L700">                                !                Dz can be FNC1:string which is used everywhere.</span>
<span id="L701">                                !                e.g. HYBRID_MAP:vgrid.nc,map,sigma2,dz</span>
<span id="L702"></span>
<span id="L703">! === module MOM_MEKE ===</span>
<span id="L704">USE_MEKE = False                !   [Boolean] default = False</span>
<span id="L705">                                ! If true, turns on the MEKE scheme which calculates a sub-grid mesoscale eddy</span>
<span id="L706">                                ! kinetic energy budget.</span>
<span id="L707"></span>
<span id="L708">! === module MOM_lateral_mixing_coeffs ===</span>
<span id="L709">USE_VARIABLE_MIXING = False     !   [Boolean] default = False</span>
<span id="L710">                                ! If true, the variable mixing code will be called.  This allows diagnostics to</span>
<span id="L711">                                ! be created even if the scheme is not used.  If KHTR_SLOPE_CFF&gt;0 or</span>
<span id="L712">                                ! KhTh_Slope_Cff&gt;0, this is set to true regardless of what is in the parameter</span>
<span id="L713">                                ! file.</span>
<span id="L714">USE_VISBECK = False             !   [Boolean] default = False</span>
<span id="L715">                                ! If true, use the Visbeck et al. (1997) formulation for</span>
<span id="L716">                                ! thickness diffusivity.</span>
<span id="L717">RESOLN_SCALED_KH = False        !   [Boolean] default = False</span>
<span id="L718">                                ! If true, the Laplacian lateral viscosity is scaled away when the first</span>
<span id="L719">                                ! baroclinic deformation radius is well resolved.</span>
<span id="L720">DEPTH_SCALED_KHTH = False       !   [Boolean] default = False</span>
<span id="L721">                                ! If true, KHTH is scaled away when the depth is shallower than a reference</span>
<span id="L722">                                ! depth: KHTH = MIN(1,H/H0)**N * KHTH, where H0 is a reference depth, controlled</span>
<span id="L723">                                ! via DEPTH_SCALED_KHTH_H0, and the exponent (N) is controlled via</span>
<span id="L724">                                ! DEPTH_SCALED_KHTH_EXP.</span>
<span id="L725">RESOLN_SCALED_KHTH = False      !   [Boolean] default = False</span>
<span id="L726">                                ! If true, the interface depth diffusivity is scaled away when the first</span>
<span id="L727">                                ! baroclinic deformation radius is well resolved.</span>
<span id="L728">RESOLN_SCALED_KHTR = False      !   [Boolean] default = False</span>
<span id="L729">                                ! If true, the epipycnal tracer diffusivity is scaled away when the first</span>
<span id="L730">                                ! baroclinic deformation radius is well resolved.</span>
<span id="L731">RESOLN_USE_EBT = False          !   [Boolean] default = False</span>
<span id="L732">                                ! If true, uses the equivalent barotropic wave speed instead of first baroclinic</span>
<span id="L733">                                ! wave for calculating the resolution function.</span>
<span id="L734">BACKSCAT_EBT_POWER = 0.0        !   [nondim] default = 0.0</span>
<span id="L735">                                ! Power to raise EBT vertical structure to when backscatter has vertical</span>
<span id="L736">                                ! structure.</span>
<span id="L737">BS_USE_SQG_STRUCT = False       !   [Boolean] default = False</span>
<span id="L738">                                ! If true, the SQG vertical structure is used for backscatter on the condition</span>
<span id="L739">                                ! that BS_EBT_power=0</span>
<span id="L740">KHTH_USE_EBT_STRUCT = False     !   [Boolean] default = False</span>
<span id="L741">                                ! If true, uses the equivalent barotropic structure as the vertical structure of</span>
<span id="L742">                                ! thickness diffusivity.</span>
<span id="L743">KHTH_USE_SQG_STRUCT = False     !   [Boolean] default = False</span>
<span id="L744">                                ! If true, uses the surface quasigeostrophic structure as the vertical structure</span>
<span id="L745">                                ! of thickness diffusivity.</span>
<span id="L746">KHTR_USE_EBT_STRUCT = False     !   [Boolean] default = False</span>
<span id="L747">                                ! If true, uses the equivalent barotropic structure as the vertical structure of</span>
<span id="L748">                                ! tracer diffusivity.</span>
<span id="L749">KHTR_USE_SQG_STRUCT = False     !   [Boolean] default = False</span>
<span id="L750">                                ! If true, uses the surface quasigeostrophic structure as the vertical structure</span>
<span id="L751">                                ! of tracer diffusivity.</span>
<span id="L752">KD_GL90_USE_EBT_STRUCT = False  !   [Boolean] default = False</span>
<span id="L753">                                ! If true, uses the equivalent barotropic structure as the vertical structure of</span>
<span id="L754">                                ! diffusivity in the GL90 scheme.</span>
<span id="L755">KD_GL90_USE_SQG_STRUCT = False  !   [Boolean] default = False</span>
<span id="L756">                                ! If true, uses the equivalent barotropic structure as the vertical structure of</span>
<span id="L757">                                ! diffusivity in the GL90 scheme.</span>
<span id="L758">KHTH_SLOPE_CFF = 0.0            !   [nondim] default = 0.0</span>
<span id="L759">                                ! The nondimensional coefficient in the Visbeck formula for the interface depth</span>
<span id="L760">                                ! diffusivity</span>
<span id="L761">KHTR_SLOPE_CFF = 0.0            !   [nondim] default = 0.0</span>
<span id="L762">                                ! The nondimensional coefficient in the Visbeck formula for the epipycnal tracer</span>
<span id="L763">                                ! diffusivity</span>
<span id="L764">USE_STORED_SLOPES = False       !   [Boolean] default = False</span>
<span id="L765">                                ! If true, the isopycnal slopes are calculated once and stored for re-use. This</span>
<span id="L766">                                ! uses more memory but avoids calling the equation of state more times than</span>
<span id="L767">                                ! should be necessary.</span>
<span id="L768">VERY_SMALL_FREQUENCY = 1.0E-17  !   [s-1] default = 1.0E-17</span>
<span id="L769">                                ! A miniscule frequency that is used to avoid division by 0.  The default value</span>
<span id="L770">                                ! is roughly (pi / (the age of the universe)).</span>
<span id="L771">USE_STANLEY_ISO = False         !   [Boolean] default = False</span>
<span id="L772">                                ! If true, turn on Stanley SGS T variance parameterization in isopycnal slope</span>
<span id="L773">                                ! code.</span>
<span id="L774">MIXING_COEFS_OBC_BUG = True     !   [Boolean] default = True</span>
<span id="L775">                                ! If false, use only interior data for thickness weighting in lateral mixing</span>
<span id="L776">                                ! coefficient calculations and to calculate stratification and other fields at</span>
<span id="L777">                                ! open boundary condition faces.</span>
<span id="L778">RESOLN_FUNCTION_OBC_BUG = True  !   [Boolean] default = True</span>
<span id="L779">                                ! If false, use only interior data for calculating the resolution functions at</span>
<span id="L780">                                ! open boundary condition faces and vertices.</span>
<span id="L781">KD_SMOOTH = 1.0E-06             !   [m2 s-1] default = 1.0E-06</span>
<span id="L782">                                ! A diapycnal diffusivity that is used to interpolate more sensible values of T</span>
<span id="L783">                                ! &amp; S into thin layers.</span>
<span id="L784">USE_QG_LEITH_GM = False         !   [Boolean] default = False</span>
<span id="L785">                                ! If true, use the QG Leith viscosity as the GM coefficient.</span>
<span id="L786"></span>
<span id="L787">! === module MOM_set_visc ===</span>
<span id="L788">SET_VISC_ANSWER_DATE = 20260703 ! default = 20260703</span>
<span id="L789">                                ! The vintage of the order of arithmetic and expressions in the set viscosity</span>
<span id="L790">                                ! calculations.  Values below 20190101 recover the answers from the end of 2018,</span>
<span id="L791">                                ! while higher values use updated and more robust forms of the same expressions.</span>
<span id="L792">                                ! Values below 20260704 use the non-reproducible power operator in place of</span>
<span id="L793">                                ! cuberoot() when finding the open distances with CHANNEL_DRAG.</span>
<span id="L794">BOTTOMDRAGLAW = True            !   [Boolean] default = True</span>
<span id="L795">                                ! If true, the bottom stress is calculated with a drag law of the form</span>
<span id="L796">                                ! c_drag*|u|*u. The velocity magnitude may be an assumed value or it may be</span>
<span id="L797">                                ! based on the actual velocity in the bottommost HBBL, depending on LINEAR_DRAG.</span>
<span id="L798">DRAG_AS_BODY_FORCE = False      !   [Boolean] default = False</span>
<span id="L799">                                ! If true, the bottom stress is imposed as an explicit body force applied over a</span>
<span id="L800">                                ! fixed distance from the bottom, rather than as an implicit calculation based</span>
<span id="L801">                                ! on an enhanced near-bottom viscosity. The thickness of the bottom boundary</span>
<span id="L802">                                ! layer is HBBL.</span>
<span id="L803">CHANNEL_DRAG = False            !   [Boolean] default = False</span>
<span id="L804">                                ! If true, the bottom drag is exerted directly on each layer proportional to the</span>
<span id="L805">                                ! fraction of the bottom it overlies.</span>
<span id="L806">LINEAR_DRAG = False             !   [Boolean] default = False</span>
<span id="L807">                                ! If LINEAR_DRAG and BOTTOMDRAGLAW are defined the drag law is</span>
<span id="L808">                                ! cdrag*DRAG_BG_VEL*u.</span>
<span id="L809">DYNAMIC_VISCOUS_ML = False      !   [Boolean] default = False</span>
<span id="L810">                                ! If true, use a bulk Richardson number criterion to determine the mixed layer</span>
<span id="L811">                                ! thickness for viscosity.</span>
<span id="L812">OMEGA = 7.2921E-05              !   [s-1] default = 7.2921E-05</span>
<span id="L813">                                ! The rotation rate of the earth.</span>
<span id="L814">HBBL = 10.0                     !   [m]</span>
<span id="L815">                                ! The thickness of a bottom boundary layer with a viscosity increased by</span>
<span id="L816">                                ! KV_EXTRA_BBL if BOTTOMDRAGLAW is not defined, or the thickness over which</span>
<span id="L817">                                ! near-bottom velocities are averaged for the drag law if BOTTOMDRAGLAW is</span>
<span id="L818">                                ! defined but LINEAR_DRAG is not.</span>
<span id="L819">CDRAG = 0.002                   !   [nondim] default = 0.003</span>
<span id="L820">                                ! CDRAG is the drag coefficient relating the magnitude of the velocity field to</span>
<span id="L821">                                ! the bottom stress. CDRAG is only used if BOTTOMDRAGLAW is defined.</span>
<span id="L822">CDRAG_MAP = False               !   [Boolean] default = False</span>
<span id="L823">                                ! If true, apply a spatially varying scaling factor to CDRAG, specified by</span>
<span id="L824">                                ! CDRAG_VAR in CDRAG_FILE.</span>
<span id="L825">BBL_USE_TIDAL_BG = False        !   [Boolean] default = False</span>
<span id="L826">                                ! Flag to use the tidal RMS amplitude in place of constant background velocity</span>
<span id="L827">                                ! for computing u* in the BBL. This flag is only used when BOTTOMDRAGLAW is true</span>
<span id="L828">                                ! and LINEAR_DRAG is false.</span>
<span id="L829">DRAG_BG_VEL = 0.05              !   [m s-1] default = 0.0</span>
<span id="L830">                                ! DRAG_BG_VEL is either the assumed bottom velocity (with LINEAR_DRAG) or an</span>
<span id="L831">                                ! unresolved  velocity that is combined with the resolved velocity to estimate</span>
<span id="L832">                                ! the velocity magnitude.  DRAG_BG_VEL is only used when BOTTOMDRAGLAW is</span>
<span id="L833">                                ! defined.</span>
<span id="L834">BBL_THICK_MIN = 0.1             !   [m] default = 0.0</span>
<span id="L835">                                ! The minimum bottom boundary layer thickness that can be used with</span>
<span id="L836">                                ! BOTTOMDRAGLAW. This might be Kv/(cdrag*drag_bg_vel) to give Kv as the minimum</span>
<span id="L837">                                ! near-bottom viscosity.</span>
<span id="L838">HTBL_SHELF_MIN = 0.1            !   [m] default = 0.1</span>
<span id="L839">                                ! The minimum top boundary layer thickness that can be used with BOTTOMDRAGLAW.</span>
<span id="L840">                                ! This might be Kv/(cdrag*drag_bg_vel) to give Kv as the minimum near-top</span>
<span id="L841">                                ! viscosity.</span>
<span id="L842">HTBL_SHELF = 10.0               !   [m] default = 10.0</span>
<span id="L843">                                ! The thickness over which near-surface velocities are averaged for the drag law</span>
<span id="L844">                                ! under an ice shelf.  By default this is the same as HBBL</span>
<span id="L845">KV = 1.0E-04                    !   [m2 s-1]</span>
<span id="L846">                                ! The background kinematic viscosity in the interior. The molecular value, ~1e-6</span>
<span id="L847">                                ! m2 s-1, may be used.</span>
<span id="L848">KV_BBL_MIN = 1.0E-04            !   [m2 s-1] default = 1.0E-04</span>
<span id="L849">                                ! The minimum viscosities in the bottom boundary layer.</span>
<span id="L850">KV_TBL_MIN = 1.0E-04            !   [m2 s-1] default = 1.0E-04</span>
<span id="L851">                                ! The minimum viscosities in the top boundary layer.</span>
<span id="L852">CORRECT_BBL_BOUNDS = False      !   [Boolean] default = False</span>
<span id="L853">                                ! If true, uses the correct bounds on the BBL thickness and viscosity so that</span>
<span id="L854">                                ! the bottom layer feels the intended drag.</span>
<span id="L855"></span>
<span id="L856">! === module MOM_thickness_diffuse ===</span>
<span id="L857">USE_THICKNESS_DIFFUSE_ANN = False !   [Boolean] default = False</span>
<span id="L858">                                ! If true, use the ANN to compute the mesoscale streamfunction for thickness</span>
<span id="L859">                                ! diffusivity.</span>
<span id="L860">KHTH = 1.0E-04                  !   [m2 s-1] default = 0.0</span>
<span id="L861">                                ! The background horizontal thickness diffusivity.</span>
<span id="L862">READ_KHTH = False               !   [Boolean] default = False</span>
<span id="L863">                                ! If true, read a file (given by KHTH_FILE) containing the spatially varying</span>
<span id="L864">                                ! horizontal isopycnal height diffusivity.</span>
<span id="L865">KHTH_MIN = 0.0                  !   [m2 s-1] default = 0.0</span>
<span id="L866">                                ! The minimum horizontal thickness diffusivity.</span>
<span id="L867">KHTH_MAX = 0.0                  !   [m2 s-1] default = 0.0</span>
<span id="L868">                                ! The maximum horizontal thickness diffusivity.</span>
<span id="L869">KHTH_MAX_CFL = 0.8              !   [nondimensional] default = 0.8</span>
<span id="L870">                                ! The maximum value of the local diffusive CFL ratio that is permitted for the</span>
<span id="L871">                                ! thickness diffusivity. 1.0 is the marginally unstable value in a pure layered</span>
<span id="L872">                                ! model, but much smaller numbers (e.g. 0.1) seem to work better for ALE-based</span>
<span id="L873">                                ! models.</span>
<span id="L874">KH_ETA_CONST = 0.0              !   [m2 s-1] default = 0.0</span>
<span id="L875">                                ! The background horizontal diffusivity of the interface heights (without</span>
<span id="L876">                                ! considering the layer density structure).  If diffusive CFL limits are</span>
<span id="L877">                                ! encountered, the diffusivities of the isopycnals and the interfaces heights</span>
<span id="L878">                                ! are scaled back proportionately.</span>
<span id="L879">KH_ETA_VEL_SCALE = 0.0          !   [m s-1] default = 0.0</span>
<span id="L880">                                ! A velocity scale that is multiplied by the grid spacing to give a contribution</span>
<span id="L881">                                ! to the horizontal diffusivity of the interface heights (without considering</span>
<span id="L882">                                ! the layer density structure).</span>
<span id="L883">DETANGLE_INTERFACES = False     !   [Boolean] default = False</span>
<span id="L884">                                ! If defined add 3-d structured enhanced interface height diffusivities to</span>
<span id="L885">                                ! horizontally smooth jagged layers.</span>
<span id="L886">KHTH_SLOPE_MAX = 0.01           !   [nondim] default = 0.01</span>
<span id="L887">                                ! A slope beyond which the calculated isopycnal slope is not reliable and is</span>
<span id="L888">                                ! scaled away.</span>
<span id="L889">KHTH_USE_FGNV_STREAMFUNCTION = False !   [Boolean] default = False</span>
<span id="L890">                                ! If true, use the streamfunction formulation of Ferrari et al., 2010, which</span>
<span id="L891">                                ! effectively emphasizes graver vertical modes by smoothing in the vertical.</span>
<span id="L892">USE_STANLEY_GM = False          !   [Boolean] default = False</span>
<span id="L893">                                ! If true, turn on Stanley SGS T variance parameterization in GM code.</span>
<span id="L894">MEKE_GM_SRC_ALT = False         !   [Boolean] default = False</span>
<span id="L895">                                ! If true, use the GM energy conversion form S^2*N^2*kappa rather than the</span>
<span id="L896">                                ! streamfunction for the GM source term.</span>
<span id="L897">MEKE_GEOMETRIC = False          !   [Boolean] default = False</span>
<span id="L898">                                ! If true, uses the GM coefficient formulation from the GEOMETRIC framework</span>
<span id="L899">                                ! (Marshall et al., 2012).</span>
<span id="L900">USE_GME = False                 !   [Boolean] default = False</span>
<span id="L901">                                ! If true, use the GM+E backscatter scheme in association with the Gent and</span>
<span id="L902">                                ! McWilliams parameterization.</span>
<span id="L903">USE_GM_WORK_BUG = False         !   [Boolean] default = False</span>
<span id="L904">                                ! If true, compute the top-layer work tendency on the u-grid with the incorrect</span>
<span id="L905">                                ! sign, for legacy reproducibility.</span>
<span id="L906"></span>
<span id="L907">! === module MOM_dynamics_split_RK2 ===</span>
<span id="L908">TIDES = False                   !   [Boolean] default = False</span>
<span id="L909">                                ! If true, apply tidal momentum forcing.</span>
<span id="L910">CALCULATE_SAL = False           !   [Boolean] default = False</span>
<span id="L911">                                ! If true, calculate self-attraction and loading.</span>
<span id="L912">USE_HA = False                  !   [Boolean] default = False</span>
<span id="L913">                                ! If true, perform inline harmonic analysis.</span>
<span id="L914">BE = 0.6                        !   [nondim] default = 0.6</span>
<span id="L915">                                ! If SPLIT is true, BE determines the relative weighting of a 2nd-order</span>
<span id="L916">                                ! Runga-Kutta baroclinic time stepping scheme (0.5) and a backward Euler scheme</span>
<span id="L917">                                ! (1) that is used for the Coriolis and inertial terms.  BE may be from 0.5 to</span>
<span id="L918">                                ! 1, but instability may occur near 0.5. BE is also applicable if SPLIT is false</span>
<span id="L919">                                ! and USE_RK2 is true.</span>
<span id="L920">BEGW = 0.0                      !   [nondim] default = 0.0</span>
<span id="L921">                                ! If SPLIT is true, BEGW is a number from 0 to 1 that controls the extent to</span>
<span id="L922">                                ! which the treatment of gravity waves is forward-backward (0) or simulated</span>
<span id="L923">                                ! backward Euler (1).  0 is almost always used. If SPLIT is false and USE_RK2 is</span>
<span id="L924">                                ! true, BEGW can be between 0 and 0.5 to damp gravity waves.</span>
<span id="L925">SET_DTBT_USE_BT_CONT = False    !   [Boolean] default = False</span>
<span id="L926">                                ! If true, use BT_CONT to calculate DTBT if possible.</span>
<span id="L927">SPLIT_BOTTOM_STRESS = False     !   [Boolean] default = False</span>
<span id="L928">                                ! If true, provide the bottom stress calculated by the vertical viscosity to the</span>
<span id="L929">                                ! barotropic solver.</span>
<span id="L930">BT_USE_LAYER_FLUXES = True      !   [Boolean] default = True</span>
<span id="L931">                                ! If true, use the summed layered fluxes plus an adjustment due to the change in</span>
<span id="L932">                                ! the barotropic velocity in the barotropic continuity equation.</span>
<span id="L933">BT_ADJ_CORR_MASS_SRC = True     !   [Boolean] default = True</span>
<span id="L934">                                ! If true, recalculates the barotropic mass source after predictor step. This</span>
<span id="L935">                                ! should make little difference in the deep ocean but appears to help for</span>
<span id="L936">                                ! vanished layers. If false, uses the same mass source as from the predictor</span>
<span id="L937">                                ! step.</span>
<span id="L938">STORE_CORIOLIS_ACCEL = True     !   [Boolean] default = True</span>
<span id="L939">                                ! If true, calculate the Coriolis accelerations at the end of each timestep for</span>
<span id="L940">                                ! use in the predictor step of the next split RK2 timestep.</span>
<span id="L941">FPMIX = False                   !   [Boolean] default = False</span>
<span id="L942">                                ! If true, add non-local momentum flux increments and diffuse down the Eulerian</span>
<span id="L943">                                ! gradient.</span>
<span id="L944">VISC_REM_BUG = True             !   [Boolean] default = False</span>
<span id="L945">                                ! If true, visc_rem_[uv] in split mode is incorrectly calculated or accounted</span>
<span id="L946">                                ! for in two places. This parameter controls the defaults of two individual</span>
<span id="L947">                                ! flags, VISC_REM_TIMESTEP_BUG in MOM_dynamics_split_RK2(b) and</span>
<span id="L948">                                ! VISC_REM_BT_WEIGHT_BUG in MOM_barotropic.</span>
<span id="L949">VISC_REM_TIMESTEP_BUG = True    !   [Boolean] default = True</span>
<span id="L950">                                ! If true, recover a bug that uses dt_pred rather than dt in vertvisc_remnant()</span>
<span id="L951">                                ! at the end of predictor stage for the following continuity() and btstep()</span>
<span id="L952">                                ! calls in the corrector step. Default of this flag is set by VISC_REM_BUG</span>
<span id="L953"></span>
<span id="L954">! === module MOM_continuity_PPM ===</span>
<span id="L955">MONOTONIC_CONTINUITY = False    !   [Boolean] default = False</span>
<span id="L956">                                ! If true, CONTINUITY_PPM uses the Colella and Woodward monotonic limiter.  The</span>
<span id="L957">                                ! default (false) is to use a simple positive definite limiter.</span>
<span id="L958">SIMPLE_2ND_PPM_CONTINUITY = False !   [Boolean] default = False</span>
<span id="L959">                                ! If true, CONTINUITY_PPM uses a simple 2nd order (arithmetic mean)</span>
<span id="L960">                                ! interpolation of the edge values. This may give better PV conservation</span>
<span id="L961">                                ! properties. While it formally reduces the accuracy of the continuity solver</span>
<span id="L962">                                ! itself in the strongly advective limit, it does not reduce the overall order</span>
<span id="L963">                                ! of accuracy of the dynamic core.</span>
<span id="L964">UPWIND_1ST_CONTINUITY = False   !   [Boolean] default = False</span>
<span id="L965">                                ! If true, CONTINUITY_PPM becomes a 1st-order upwind continuity solver.  This</span>
<span id="L966">                                ! scheme is highly diffusive but may be useful for debugging or in single-column</span>
<span id="L967">                                ! mode where its minimal stencil is useful.</span>
<span id="L968">ETA_TOLERANCE = 1.25E-09        !   [m] default = 1.25E-09</span>
<span id="L969">                                ! The tolerance for the differences between the barotropic and baroclinic</span>
<span id="L970">                                ! estimates of the sea surface height due to the fluxes through each face.  The</span>
<span id="L971">                                ! total tolerance for SSH is 4 times this value.  The default is</span>
<span id="L972">                                ! 0.5*NK*ANGSTROM, and this should not be set less than about</span>
<span id="L973">                                ! 10^-15*MAXIMUM_DEPTH.</span>
<span id="L974">VELOCITY_TOLERANCE = 3.0E+08    !   [m s-1] default = 3.0E+08</span>
<span id="L975">                                ! The tolerance for barotropic velocity discrepancies between the barotropic</span>
<span id="L976">                                ! solution and  the sum of the layer thicknesses.</span>
<span id="L977">CONT_PPM_AGGRESS_ADJUST = False !   [Boolean] default = False</span>
<span id="L978">                                ! If true, allow the adjusted velocities to have a relative CFL change up to</span>
<span id="L979">                                ! 0.5.</span>
<span id="L980">CONT_PPM_VOLUME_BASED_CFL = False !   [Boolean] default = False</span>
<span id="L981">                                ! If true, use the ratio of the open face lengths to the tracer cell areas when</span>
<span id="L982">                                ! estimating CFL numbers.  The default is set by CONT_PPM_AGGRESS_ADJUST.</span>
<span id="L983">CONTINUITY_CFL_LIMIT = 0.5      !   [nondim] default = 0.5</span>
<span id="L984">                                ! The maximum CFL of the adjusted velocities.</span>
<span id="L985">CONT_PPM_BETTER_ITER = True     !   [Boolean] default = True</span>
<span id="L986">                                ! If true, stop corrective iterations using a velocity based criterion and only</span>
<span id="L987">                                ! stop if the iteration is better than all predecessors.</span>
<span id="L988">CONT_PPM_USE_VISC_REM_MAX = True !   [Boolean] default = True</span>
<span id="L989">                                ! If true, use more appropriate limiting bounds for corrections in strongly</span>
<span id="L990">                                ! viscous columns.</span>
<span id="L991">CONT_PPM_MARGINAL_FACE_AREAS = True !   [Boolean] default = True</span>
<span id="L992">                                ! If true, use the marginal face areas from the continuity solver for use as the</span>
<span id="L993">                                ! weights in the barotropic solver. Otherwise use the transport averaged areas.</span>
<span id="L994">CONT_USE_H_MARG_MIN = False     !   [Boolean] default = False</span>
<span id="L995">                                ! If true, the marginal thickness used and returned from continuity is bounded</span>
<span id="L996">                                ! from below by a sub-roundoff value.  Otherwise the minimum is a large negative</span>
<span id="L997">                                ! value to recreate previous answers.</span>
<span id="L998"></span>
<span id="L999">! === module MOM_CoriolisAdv ===</span>
<span id="L1000">NOSLIP = False                  !   [Boolean] default = False</span>
<span id="L1001">                                ! If true, no slip boundary conditions are used; otherwise free slip boundary</span>
<span id="L1002">                                ! conditions are assumed. The implementation of the free slip BCs on a C-grid is</span>
<span id="L1003">                                ! much cleaner than the no slip BCs. The use of free slip BCs is strongly</span>
<span id="L1004">                                ! encouraged, and no slip BCs are not used with the biharmonic viscosity.</span>
<span id="L1005">CORIOLIS_EN_DIS = False         !   [Boolean] default = False</span>
<span id="L1006">                                ! If true, two estimates of the thickness fluxes are used to estimate the</span>
<span id="L1007">                                ! Coriolis term, and the one that dissipates energy relative to the other one is</span>
<span id="L1008">                                ! used.</span>
<span id="L1009">CORIOLIS_SCHEME = &quot;SADOURNY75_ENERGY&quot; ! default = &quot;SADOURNY75_ENERGY&quot;</span>
<span id="L1010">                                ! CORIOLIS_SCHEME selects the discretization for the Coriolis terms. Valid</span>
<span id="L1011">                                ! values are:</span>
<span id="L1012">                                !    SADOURNY75_ENERGY - Sadourny, 1975; energy cons.</span>
<span id="L1013">                                !    ARAKAWA_HSU90     - Arakawa &amp; Hsu, 1990</span>
<span id="L1014">                                !    SADOURNY75_ENSTRO - Sadourny, 1975; enstrophy cons.</span>
<span id="L1015">                                !    ARAKAWA_LAMB81    - Arakawa &amp; Lamb, 1981; En. + Enst.</span>
<span id="L1016">                                !    ARAKAWA_LAMB_BLEND - A blend of Arakawa &amp; Lamb with</span>
<span id="L1017">                                !                         Arakawa &amp; Hsu and Sadourny energy</span>
<span id="L1018">                                !    WENOVI5TH_PV_ENSTRO   - 5th-order WENO PV enstrophy</span>
<span id="L1019">                                !    WENOVI3RD_PV_ENSTRO   - 3rd-order WENO PV enstrophy</span>
<span id="L1020">                                !    WENOVI7TH_PV_ENSTRO  - 7th-order WENO PV enstrophy</span>
<span id="L1021">BOUND_CORIOLIS = True           !   [Boolean] default = False</span>
<span id="L1022">                                ! If true, the Coriolis terms at u-points are bounded by the four estimates of</span>
<span id="L1023">                                ! (f+rv)v from the four neighboring v-points, and similarly at v-points.  This</span>
<span id="L1024">                                ! option would have no effect on the SADOURNY Coriolis scheme if it were</span>
<span id="L1025">                                ! possible to use centered difference thickness fluxes.</span>
<span id="L1026">KE_SCHEME = &quot;KE_ARAKAWA&quot;        ! default = &quot;KE_ARAKAWA&quot;</span>
<span id="L1027">                                ! KE_SCHEME selects the discretization for acceleration due to the kinetic</span>
<span id="L1028">                                ! energy gradient. Valid values are:</span>
<span id="L1029">                                !    KE_ARAKAWA, KE_SIMPLE_GUDONOV, KE_GUDONOV, KE_UP3</span>
<span id="L1030">PV_ADV_SCHEME = &quot;PV_ADV_CENTERED&quot; ! default = &quot;PV_ADV_CENTERED&quot;</span>
<span id="L1031">                                ! PV_ADV_SCHEME selects the discretization for PV advection. Valid values are:</span>
<span id="L1032">                                !    PV_ADV_CENTERED - centered (aka Sadourny, 75)</span>
<span id="L1033">                                !    PV_ADV_UPWIND1  - upwind, first order</span>
<span id="L1034"></span>
<span id="L1035">! === module MOM_PressureForce ===</span>
<span id="L1036">ANALYTIC_FV_PGF = False         !   [Boolean] default = True</span>
<span id="L1037">                                ! If true the pressure gradient forces are calculated with a finite volume form</span>
<span id="L1038">                                ! that analytically integrates the equations of state in pressure to avoid any</span>
<span id="L1039">                                ! possibility of numerical thermobaric instability, as described in Adcroft et</span>
<span id="L1040">                                ! al., O. Mod. (2008).</span>
<span id="L1041"></span>
<span id="L1042">! === module MOM_PressureForce_Mont ===</span>
<span id="L1043"></span>
<span id="L1044">! === module MOM_Zanna_Bolton ===</span>
<span id="L1045">USE_ZB2020 = False              !   [Boolean] default = False</span>
<span id="L1046">                                ! If true, turns on Zanna-Bolton-2020 (ZB) subgrid momentum parameterization of</span>
<span id="L1047">                                ! mesoscale eddies.</span>
<span id="L1048"></span>
<span id="L1049">! === module MOM_hor_visc ===</span>
<span id="L1050">USE_CIRCULATION_IN_HORVISC = False !   [Boolean] default = False</span>
<span id="L1051">                                ! Use circulation theorem to compute vorticity in horvisc module (for ZB20 or</span>
<span id="L1052">                                ! Leith)</span>
<span id="L1053">USE_CONT_THICKNESS = False      !   [Boolean] default = False</span>
<span id="L1054">                                ! If true, use thickness at velocity points from continuity solver. This option</span>
<span id="L1055">                                ! currently only works with split mode.</span>
<span id="L1056">LAPLACIAN = False               !   [Boolean] default = False</span>
<span id="L1057">                                ! If true, use a Laplacian horizontal viscosity.</span>
<span id="L1058">BIHARMONIC = True               !   [Boolean] default = True</span>
<span id="L1059">                                ! If true, use a biharmonic horizontal viscosity. BIHARMONIC may be used with</span>
<span id="L1060">                                ! LAPLACIAN.</span>
<span id="L1061">AH = 0.0                        !   [m4 s-1] default = 0.0</span>
<span id="L1062">                                ! The background biharmonic horizontal viscosity.</span>
<span id="L1063">AH_VEL_SCALE = 0.003            !   [m s-1] default = 0.0</span>
<span id="L1064">                                ! The velocity scale which is multiplied by the cube of the grid spacing to</span>
<span id="L1065">                                ! calculate the biharmonic viscosity. The final viscosity is the largest of this</span>
<span id="L1066">                                ! scaled viscosity, the Smagorinsky and Leith viscosities, and AH.</span>
<span id="L1067">AH_TIME_SCALE = 0.0             !   [s] default = 0.0</span>
<span id="L1068">                                ! A time scale whose inverse is multiplied by the fourth power of the grid</span>
<span id="L1069">                                ! spacing to calculate biharmonic viscosity. The final viscosity is the largest</span>
<span id="L1070">                                ! of all viscosity formulations in use. 0.0 means that it&#x27;s not used.</span>
<span id="L1071">SMAGORINSKY_AH = True           !   [Boolean] default = False</span>
<span id="L1072">                                ! If true, use a biharmonic Smagorinsky nonlinear eddy viscosity.</span>
<span id="L1073">LEITH_AH = False                !   [Boolean] default = False</span>
<span id="L1074">                                ! If true, use a biharmonic Leith nonlinear eddy viscosity.</span>
<span id="L1075">USE_LEITHY = False              !   [Boolean] default = False</span>
<span id="L1076">                                ! If true, use a biharmonic Leith nonlinear eddy viscosity together with a</span>
<span id="L1077">                                ! harmonic backscatter.</span>
<span id="L1078">BOUND_AH = True                 !   [Boolean] default = True</span>
<span id="L1079">                                ! If true, the biharmonic coefficient is locally limited to be stable.</span>
<span id="L1080">RE_AH = 0.0                     !   [nondim] default = 0.0</span>
<span id="L1081">                                ! If nonzero, the biharmonic coefficient is scaled so that the biharmonic</span>
<span id="L1082">                                ! Reynolds number is equal to this.</span>
<span id="L1083">SMAG_BI_CONST = 0.06            !   [nondim] default = 0.0</span>
<span id="L1084">                                ! The nondimensional biharmonic Smagorinsky constant, typically 0.015 - 0.06.</span>
<span id="L1085">BOUND_CORIOLIS_BIHARM = True    !   [Boolean] default = True</span>
<span id="L1086">                                ! If true use a viscosity that increases with the square of the velocity shears,</span>
<span id="L1087">                                ! so that the resulting viscous drag is of comparable magnitude to the Coriolis</span>
<span id="L1088">                                ! terms when the velocity differences between adjacent grid points is</span>
<span id="L1089">                                ! 0.5*BOUND_CORIOLIS_VEL.  The default is the value of BOUND_CORIOLIS (or</span>
<span id="L1090">                                ! false).</span>
<span id="L1091">BOUND_CORIOLIS_VEL = 10.0       !   [m s-1] default = 10.0</span>
<span id="L1092">                                ! The velocity scale at which BOUND_CORIOLIS_BIHARM causes the biharmonic drag</span>
<span id="L1093">                                ! to have comparable magnitude to the Coriolis acceleration.  The default is set</span>
<span id="L1094">                                ! by MAXVEL.</span>
<span id="L1095">USE_LAND_MASK_FOR_HVISC = False !   [Boolean] default = True</span>
<span id="L1096">                                ! If true, use the land mask for the computation of thicknesses at velocity</span>
<span id="L1097">                                ! locations. This eliminates the dependence on arbitrary values over land or</span>
<span id="L1098">                                ! outside of the domain.</span>
<span id="L1099">HORVISC_BOUND_COEF = 0.8        !   [nondim] default = 0.8</span>
<span id="L1100">                                ! The nondimensional coefficient of the ratio of the viscosity bounds to the</span>
<span id="L1101">                                ! theoretical maximum for stability without considering other terms.</span>
<span id="L1102">FRICTWORK_BUG = False           !   [Boolean] default = False</span>
<span id="L1103">                                ! If true, retain an answer-changing bug in calculating the FrictWork, which</span>
<span id="L1104">                                ! cancels the h in thickness flux and the h at velocity point. This is not</span>
<span id="L1105">                                ! recommended.</span>
<span id="L1106">OBC_SPECIFIED_STRAIN_BUG = True !   [Boolean] default = True</span>
<span id="L1107">                                ! If true, recover a bug that specified shear strain option at open boundaries</span>
<span id="L1108">                                ! cannot be applied.</span>
<span id="L1109"></span>
<span id="L1110">! === module MOM_vert_friction ===</span>
<span id="L1111">VERT_FRICTION_ANSWER_DATE = 99991231 ! default = 99991231</span>
<span id="L1112">                                ! The vintage of the order of arithmetic and expressions in the viscous</span>
<span id="L1113">                                ! calculations.  Values below 20190101 recover the answers from the end of 2018,</span>
<span id="L1114">                                ! while higher values use expressions that do not use an arbitrary hard-coded</span>
<span id="L1115">                                ! maximum viscous coupling coefficient between layers.  Values below 20230601</span>
<span id="L1116">                                ! recover a form of the viscosity within the mixed layer that breaks up the</span>
<span id="L1117">                                ! magnitude of the wind stress in some non-Boussinesq cases.</span>
<span id="L1118">DIRECT_STRESS = True            !   [Boolean] default = False</span>
<span id="L1119">                                ! If true, the wind stress is distributed over the topmost HMIX_STRESS of fluid</span>
<span id="L1120">                                ! (like in HYCOM), and an added mixed layer viscosity or a physically based</span>
<span id="L1121">                                ! boundary layer turbulence parameterization is not needed for stability.</span>
<span id="L1122">VERTVISC_OBC_STRESS_BUG = True  !   [Boolean] default = True</span>
<span id="L1123">                                ! If true, recover a bug that applies the surface wind stress as a boundary</span>
<span id="L1124">                                ! condition at open boundary points in vertvisc.</span>
<span id="L1125">FIXED_DEPTH_LOTW_ML = False     !   [Boolean] default = False</span>
<span id="L1126">                                ! If true, use a Law-of-the-wall prescription for the mixed layer viscosity</span>
<span id="L1127">                                ! within a boundary layer that is the lesser of HMIX_FIXED and the total depth</span>
<span id="L1128">                                ! of the ocean in a column.</span>
<span id="L1129">LOTW_VISCOUS_ML_FLOOR = False   !   [Boolean] default = False</span>
<span id="L1130">                                ! If true, use a Law-of-the-wall prescription to set a lower bound on the</span>
<span id="L1131">                                ! viscous coupling between layers within the surface boundary layer, based the</span>
<span id="L1132">                                ! distance of interfaces from the surface.  This only acts when there are large</span>
<span id="L1133">                                ! changes in the thicknesses of successive layers or when the viscosity is set</span>
<span id="L1134">                                ! externally and the wind stress has subsequently increased.</span>
<span id="L1135">VON_KARMAN_CONST = 0.41         !   [nondim] default = 0.41</span>
<span id="L1136">                                ! The value the von Karman constant as used for mixed layer viscosity.</span>
<span id="L1137">HARMONIC_VISC = True            !   [Boolean] default = False</span>
<span id="L1138">                                ! If true, use the harmonic mean thicknesses for calculating the vertical</span>
<span id="L1139">                                ! viscosity.</span>
<span id="L1140">HARMONIC_BL_SCALE = 0.0         !   [nondim] default = 0.0</span>
<span id="L1141">                                ! A scale to determine when water is in the boundary layers based solely on</span>
<span id="L1142">                                ! harmonic mean thicknesses for the purpose of determining the extent to which</span>
<span id="L1143">                                ! the thicknesses used in the viscosities are upwinded.</span>
<span id="L1144">HMIX_FIXED = 20.0               !   [m]</span>
<span id="L1145">                                ! The prescribed depth over which the near-surface viscosity and diffusivity are</span>
<span id="L1146">                                ! elevated when the bulk mixed layer is not used.</span>
<span id="L1147">HMIX_STRESS = 20.0              !   [m] default = 20.0</span>
<span id="L1148">                                ! The depth over which the wind stress is applied if DIRECT_STRESS is true.</span>
<span id="L1149">USE_GL90_IN_SSW = False         !   [Boolean] default = False</span>
<span id="L1150">                                ! If true, use simpler method to calculate 1/N^2 in GL90 vertical viscosity</span>
<span id="L1151">                                ! coefficient. This method is valid in stacked shallow water mode.</span>
<span id="L1152">KV_ML_INVZ2 = 0.0               !   [m2 s-1] default = 0.0</span>
<span id="L1153">                                ! An extra kinematic viscosity in a mixed layer of thickness HMIX_FIXED, with</span>
<span id="L1154">                                ! the actual viscosity scaling as 1/(z*HMIX_FIXED)^2, where z is the distance</span>
<span id="L1155">                                ! from the surface, to allow for finite wind stresses to be transmitted through</span>
<span id="L1156">                                ! infinitesimally thin surface layers.  This is an older option for numerical</span>
<span id="L1157">                                ! convenience without a strong physical basis, and its use is now discouraged.</span>
<span id="L1158">CFL_TRUNCATE = 0.5              !   [nondim] default = 0.5</span>
<span id="L1159">                                ! The value of the CFL number that will cause velocity components to be</span>
<span id="L1160">                                ! truncated; instability can occur past 0.5.</span>
<span id="L1161">CFL_REPORT_FOLLOW = False       !   [Boolean] default = False</span>
<span id="L1162">                                ! Whether the reporting CFL should follow the current value of the truncation</span>
<span id="L1163">                                ! CFL (which may change if the truncation value is ramping over time).</span>
<span id="L1164">CFL_REPORT = 0.5                !   [nondim] default = 0.5</span>
<span id="L1165">                                ! The value of the CFL number that causes accelerations to be reported; the</span>
<span id="L1166">                                ! default is CFL_TRUNCATE.</span>
<span id="L1167">CFL_TRUNCATE_RAMP_TIME = 0.0    !   [s] default = 0.0</span>
<span id="L1168">                                ! The time over which the CFL truncation value is ramped up at the beginning of</span>
<span id="L1169">                                ! the run.</span>
<span id="L1170">CFL_TRUNCATE_START = 0.0        !   [nondim] default = 0.0</span>
<span id="L1171">                                ! The start value of the truncation CFL number used when ramping up CFL_TRUNC.</span>
<span id="L1172">STOKES_MIXING_COMBINED = False  !   [Boolean] default = False</span>
<span id="L1173">                                ! Flag to use Stokes drift Mixing via the Lagrangian  current (Eulerian plus</span>
<span id="L1174">                                ! Stokes drift).  Still needs work and testing, so not recommended for use.</span>
<span id="L1175">VEL_UNDERFLOW = 1.0E-30         !   [m s-1] default = 0.0</span>
<span id="L1176">                                ! A negligibly small velocity magnitude below which velocity components are set</span>
<span id="L1177">                                ! to 0.  A reasonable value might be 1e-30 m/s, which is less than an Angstrom</span>
<span id="L1178">                                ! divided by the age of the universe.</span>
<span id="L1179"></span>
<span id="L1180">! === module MOM_barotropic ===</span>
<span id="L1181">USE_BT_CONT_TYPE = True         !   [Boolean] default = True</span>
<span id="L1182">                                ! If true, use a structure with elements that describe effective face areas from</span>
<span id="L1183">                                ! the summed continuity solver as a function the barotropic flow in coupling</span>
<span id="L1184">                                ! between the barotropic and baroclinic flow.  This is only used if SPLIT is</span>
<span id="L1185">                                ! true.</span>
<span id="L1186">INTEGRAL_BT_CONTINUITY = False  !   [Boolean] default = False</span>
<span id="L1187">                                ! If true, use the time-integrated velocity over the barotropic steps to</span>
<span id="L1188">                                ! determine the integrated transports used to update the continuity equation.</span>
<span id="L1189">                                ! Otherwise the transports are the sum of the transports based on a series of</span>
<span id="L1190">                                ! instantaneous velocities and the BT_CONT_TYPE for transports.  This is only</span>
<span id="L1191">                                ! valid if USE_BT_CONT_TYPE = True.</span>
<span id="L1192">BOUND_BT_CORRECTION = True      !   [Boolean] default = False</span>
<span id="L1193">                                ! If true, the corrective pseudo mass-fluxes into the barotropic solver are</span>
<span id="L1194">                                ! limited to values that require less than maxCFL_BT_cont to be accommodated.</span>
<span id="L1195">BT_CONT_CORR_BOUNDS = True      !   [Boolean] default = True</span>
<span id="L1196">                                ! If true, and BOUND_BT_CORRECTION is true, use the BT_cont_type variables to</span>
<span id="L1197">                                ! set limits determined by MAXCFL_BT_CONT on the CFL number of the velocities</span>
<span id="L1198">                                ! that are likely to be driven by the corrective mass fluxes.</span>
<span id="L1199">ADJUST_BT_CONT = False          !   [Boolean] default = False</span>
<span id="L1200">                                ! If true, adjust the curve fit to the BT_cont type that is used by the</span>
<span id="L1201">                                ! barotropic solver to match the transport about which the flow is being</span>
<span id="L1202">                                ! linearized.</span>
<span id="L1203">GRADUAL_BT_ICS = False          !   [Boolean] default = False</span>
<span id="L1204">                                ! If true, adjust the initial conditions for the barotropic solver to the values</span>
<span id="L1205">                                ! from the layered solution over a whole timestep instead of instantly. This is</span>
<span id="L1206">                                ! a decent approximation to the inclusion of sum(u dh_dt) while also correcting</span>
<span id="L1207">                                ! for truncation errors.</span>
<span id="L1208">BT_USE_VISC_REM_U_UH0 = False   !   [Boolean] default = False</span>
<span id="L1209">                                ! If true, use the viscous remnants when estimating the barotropic velocities</span>
<span id="L1210">                                ! that were used to calculate uh0 and vh0.  False is probably the better choice.</span>
<span id="L1211">BT_PROJECT_VELOCITY = True      !   [Boolean] default = False</span>
<span id="L1212">                                ! If true, step the barotropic velocity first and project out the velocity</span>
<span id="L1213">                                ! tendency by 1+BEBT when calculating the transport.  The default (false) is to</span>
<span id="L1214">                                ! use a predictor continuity step to find the pressure field, and then to do a</span>
<span id="L1215">                                ! corrector continuity step using a weighted average of the old and new</span>
<span id="L1216">                                ! velocities, with weights of (1-BEBT) and BEBT.</span>
<span id="L1217">BT_NONLIN_STRESS = False        !   [Boolean] default = False</span>
<span id="L1218">                                ! If true, use the full depth of the ocean at the start of the barotropic step</span>
<span id="L1219">                                ! when calculating the surface stress contribution to the barotropic</span>
<span id="L1220">                                ! acclerations.  Otherwise use the depth based on bathyT.</span>
<span id="L1221">DYNAMIC_SURFACE_PRESSURE = False !   [Boolean] default = False</span>
<span id="L1222">                                ! If true, add a dynamic pressure due to a viscous ice shelf, for instance.</span>
<span id="L1223">BT_CORIOLIS_SCALE = 1.0         !   [nondim] default = 1.0</span>
<span id="L1224">                                ! A factor by which the barotropic Coriolis anomaly terms are scaled.</span>
<span id="L1225">BAROTROPIC_ANSWER_DATE = 99991231 ! default = 99991231</span>
<span id="L1226">                                ! The vintage of the expressions in the barotropic solver. Values below 20190101</span>
<span id="L1227">                                ! recover the answers from the end of 2018, while higher values use more</span>
<span id="L1228">                                ! efficient or general expressions.</span>
<span id="L1229">VISC_REM_BT_WEIGHT_BUG = True   !   [Boolean] default = True</span>
<span id="L1230">                                ! If true, recover a bug in barotropic solver that uses an unnormalized weight</span>
<span id="L1231">                                ! function for vertical averages of baroclinic velocity and forcing. Default of</span>
<span id="L1232">                                ! this flag is set by VISC_REM_BUG.</span>
<span id="L1233">DTBT_RESTART_BUG = True         !   [Boolean] default = True</span>
<span id="L1234">                                ! If true, recover a bug where the barotropic timestep DTBT read from a restart</span>
<span id="L1235">                                ! file is immediately overridden by a recalculation on the first dynamics step.</span>
<span id="L1236">TIDAL_SAL_FLATHER = False       !   [Boolean] default = False</span>
<span id="L1237">                                ! If true, then apply adjustments to the external gravity wave speed used with</span>
<span id="L1238">                                ! the Flather OBC routine consistent with the barotropic solver. This applies to</span>
<span id="L1239">                                ! cases with  tidal forcing using the scalar self-attraction approximation. The</span>
<span id="L1240">                                ! default is currently False in order to retain previous answers but should be</span>
<span id="L1241">                                ! set to True for new experiments</span>
<span id="L1242">SADOURNY = True                 !   [Boolean] default = True</span>
<span id="L1243">                                ! If true, the Coriolis terms are discretized with the Sadourny (1975) energy</span>
<span id="L1244">                                ! conserving scheme, otherwise the Arakawa &amp; Hsu scheme is used.  If the</span>
<span id="L1245">                                ! internal deformation radius is not resolved, the Sadourny scheme should</span>
<span id="L1246">                                ! probably be used.</span>
<span id="L1247">BT_THICK_SCHEME = &quot;FROM_BT_CONT&quot; ! default = &quot;FROM_BT_CONT&quot;</span>
<span id="L1248">                                ! A string describing the scheme that is used to set the open face areas used</span>
<span id="L1249">                                ! for barotropic transport and the relative weights of the accelerations. Valid</span>
<span id="L1250">                                ! values are:</span>
<span id="L1251">                                !    ARITHMETIC - arithmetic mean layer thicknesses</span>
<span id="L1252">                                !    HARMONIC - harmonic mean layer thicknesses</span>
<span id="L1253">                                !    HYBRID (the default) - use arithmetic means for</span>
<span id="L1254">                                !       layers above the shallowest bottom, the harmonic</span>
<span id="L1255">                                !       mean for layers below, and a weighted average for</span>
<span id="L1256">                                !       layers that straddle that depth</span>
<span id="L1257">                                !    FROM_BT_CONT - use the average thicknesses kept</span>
<span id="L1258">                                !       in the h_u and h_v fields of the BT_cont_type</span>
<span id="L1259">BT_STRONG_DRAG = False          !   [Boolean] default = False</span>
<span id="L1260">                                ! If true, use a stronger estimate of the retarding effects of strong bottom</span>
<span id="L1261">                                ! drag, by making it implicit with the barotropic time-step instead of implicit</span>
<span id="L1262">                                ! with the baroclinic time-step and dividing by the number of barotropic steps.</span>
<span id="L1263">BT_LINEAR_WAVE_DRAG = False     !   [Boolean] default = False</span>
<span id="L1264">                                ! If true, apply a linear drag to the barotropic velocities, using rates set by</span>
<span id="L1265">                                ! lin_drag_u &amp; _v divided by the depth of the ocean.  This was introduced to</span>
<span id="L1266">                                ! facilitate tide modeling.</span>
<span id="L1267">BT_LINEAR_FREQ_DRAG = False     !   [Boolean] default = False</span>
<span id="L1268">                                ! If true, apply frequency-dependent drag to the tidal velocities. The streaming</span>
<span id="L1269">                                ! band-pass filter must be turned on.</span>
<span id="L1270">CLIP_BT_VELOCITY = False        !   [Boolean] default = False</span>
<span id="L1271">                                ! If true, limit any velocity components that exceed CFL_TRUNCATE.  This should</span>
<span id="L1272">                                ! only be used as a desperate debugging measure.</span>
<span id="L1273">MAXCFL_BT_CONT = 0.25           !   [nondim] default = 0.25</span>
<span id="L1274">                                ! The maximum permitted CFL number associated with the barotropic accelerations</span>
<span id="L1275">                                ! from the summed velocities times the time-derivatives of thicknesses.</span>
<span id="L1276">DT_BT_FILTER = -0.25            !   [sec or nondim] default = -0.25</span>
<span id="L1277">                                ! A time-scale over which the barotropic mode solutions are filtered, in seconds</span>
<span id="L1278">                                ! if positive, or as a fraction of DT if negative. When used this can never be</span>
<span id="L1279">                                ! taken to be longer than 2*dt.  Set this to 0 to apply no filtering.</span>
<span id="L1280">G_BT_EXTRA = 0.0                !   [nondim] default = 0.0</span>
<span id="L1281">                                ! A nondimensional factor by which gtot is enhanced.</span>
<span id="L1282">SSH_EXTRA = 10.0                !   [m] default = 10.0</span>
<span id="L1283">                                ! An estimate of how much higher SSH might get, for use in calculating the safe</span>
<span id="L1284">                                ! external wave speed. The default is the minimum of 10 m or 5% of</span>
<span id="L1285">                                ! MAXIMUM_DEPTH.</span>
<span id="L1286">LINEARIZED_BT_CORIOLIS = True   !   [Boolean] default = True</span>
<span id="L1287">                                ! If true use the bottom depth instead of the total water column thickness in</span>
<span id="L1288">                                ! the barotropic Coriolis term calculations.</span>
<span id="L1289">BEBT = 0.2                      !   [nondim] default = 0.1</span>
<span id="L1290">                                ! BEBT determines whether the barotropic time stepping uses the forward-backward</span>
<span id="L1291">                                ! time-stepping scheme or a backward Euler scheme. BEBT is valid in the range</span>
<span id="L1292">                                ! from 0 (for a forward-backward treatment of nonrotating gravity waves) to 1</span>
<span id="L1293">                                ! (for a backward Euler treatment). In practice, BEBT must be greater than about</span>
<span id="L1294">                                ! 0.05.</span>
<span id="L1295">DTBT = -0.9                     !   [s or nondim] default = -0.98</span>
<span id="L1296">                                ! The barotropic time step, in s. DTBT is only used with the split explicit time</span>
<span id="L1297">                                ! stepping. To set the time step automatically based the maximum stable value</span>
<span id="L1298">                                ! use 0, or a negative value gives the fraction of the stable value. Setting</span>
<span id="L1299">                                ! DTBT to 0 is the same as setting it to -0.98. The value of DTBT that will</span>
<span id="L1300">                                ! actually be used is an integer fraction of DT, rounding down.</span>
<span id="L1301">BT_USE_OLD_CORIOLIS_BRACKET_BUG = False !   [Boolean] default = False</span>
<span id="L1302">                                ! If True, use an order of operations that is not bitwise rotationally symmetric</span>
<span id="L1303">                                ! in the meridional Coriolis term of the barotropic solver.</span>
<span id="L1304">MASK_COASTAL_PRESSURE_FORCE = False !   [Boolean] default = False</span>
<span id="L1305">                                ! If true, use the land masks to zero out the diagnosed barotropic pressure</span>
<span id="L1306">                                ! gradient accelerations at coastal or land points.  This changes diagnostics</span>
<span id="L1307">                                ! and improves the reproducibility of certain debugging checksums, but it does</span>
<span id="L1308">                                ! not alter the solutions themselves.</span>
<span id="L1309"></span>
<span id="L1310">! === module MOM_mixed_layer_restrat ===</span>
<span id="L1311">MIXEDLAYER_RESTRAT = False      !   [Boolean] default = False</span>
<span id="L1312">                                ! If true, a density-gradient dependent re-stratifying flow is imposed in the</span>
<span id="L1313">                                ! mixed layer. Can be used in ALE mode without restriction but in layer mode can</span>
<span id="L1314">                                ! only be used if BULKMIXEDLAYER is true.</span>
<span id="L1315"></span>
<span id="L1316">! === module MOM_diagnostics ===</span>
<span id="L1317">DIAG_EBT_MONO_N2_COLUMN_FRACTION = 0.0 !   [nondim] default = 0.0</span>
<span id="L1318">                                ! The lower fraction of water column over which N2 is limited as monotonic for</span>
<span id="L1319">                                ! the purposes of calculating the equivalent barotropic wave speed.</span>
<span id="L1320">DIAG_EBT_MONO_N2_DEPTH = -1.0   !   [m] default = -1.0</span>
<span id="L1321">                                ! The depth below which N2 is limited as monotonic for the purposes of</span>
<span id="L1322">                                ! calculating the equivalent barotropic wave speed.</span>
<span id="L1323">INTERNAL_WAVE_SPEED_TOL = 0.001 !   [nondim] default = 0.001</span>
<span id="L1324">                                ! The fractional tolerance for finding the wave speeds.</span>
<span id="L1325">INTERNAL_WAVE_SPEED_MIN = 0.0   !   [m s-1] default = 0.0</span>
<span id="L1326">                                ! A floor in the first mode speed below which 0 used instead.</span>
<span id="L1327">INTERNAL_WAVE_SPEED_BETTER_EST = True !   [Boolean] default = True</span>
<span id="L1328">                                ! If true, use a more robust estimate of the first mode wave speed as the</span>
<span id="L1329">                                ! starting point for iterations.</span>
<span id="L1330">INTWAVE_REMAPPING_USE_OM4_SUBCELLS = True !   [Boolean] default = True</span>
<span id="L1331">                                ! If true, use the OM4 remapping-via-subcells algorithm for calculating EBT</span>
<span id="L1332">                                ! structure. See REMAPPING_USE_OM4_SUBCELLS for details. We recommend setting</span>
<span id="L1333">                                ! this option to false.</span>
<span id="L1334"></span>
<span id="L1335">! === module MOM_diabatic_driver ===</span>
<span id="L1336">! The following parameters are used for diabatic processes.</span>
<span id="L1337">USE_LEGACY_DIABATIC_DRIVER = True !   [Boolean] default = True</span>
<span id="L1338">                                ! If true, use a legacy version of the diabatic subroutine. This is temporary</span>
<span id="L1339">                                ! and is needed to avoid change in answers.</span>
<span id="L1340">ENERGETICS_SFC_PBL = False      !   [Boolean] default = False</span>
<span id="L1341">                                ! If true, use an implied energetics planetary boundary layer scheme to</span>
<span id="L1342">                                ! determine the diffusivity and viscosity in the surface boundary layer.</span>
<span id="L1343">EPBL_IS_ADDITIVE = True         !   [Boolean] default = True</span>
<span id="L1344">                                ! If true, the diffusivity from ePBL is added to all other diffusivities.</span>
<span id="L1345">                                ! Otherwise, the larger of kappa-shear and ePBL diffusivities are used.</span>
<span id="L1346">INTERNAL_TIDES = False          !   [Boolean] default = False</span>
<span id="L1347">                                ! If true, use the code that advances a separate set of equations for the</span>
<span id="L1348">                                ! internal tide energy density.</span>
<span id="L1349">MASSLESS_MATCH_TARGETS = True   !   [Boolean] default = True</span>
<span id="L1350">                                ! If true, the temperature and salinity of massless layers are kept consistent</span>
<span id="L1351">                                ! with their target densities. Otherwise the properties of massless layers</span>
<span id="L1352">                                ! evolve diffusively to match massive neighboring layers.</span>
<span id="L1353">AGGREGATE_FW_FORCING = True     !   [Boolean] default = True</span>
<span id="L1354">                                ! If true, the net incoming and outgoing fresh water fluxes are combined and</span>
<span id="L1355">                                ! applied as either incoming or outgoing depending on the sign of the net. If</span>
<span id="L1356">                                ! false, the net incoming fresh water flux is added to the model and thereafter</span>
<span id="L1357">                                ! the net outgoing is removed from the topmost non-vanished layers of the</span>
<span id="L1358">                                ! updated state. This does not apply to submarine melt (srunoff) which is</span>
<span id="L1359">                                ! handled separately.</span>
<span id="L1360">MIX_BOUNDARY_TRACERS = True     !   [Boolean] default = True</span>
<span id="L1361">                                ! If true, mix the passive tracers in massless layers at the bottom into the</span>
<span id="L1362">                                ! interior as though a diffusivity of KD_MIN_TR were operating.</span>
<span id="L1363">KD_MIN_TR = 1.0E-05             !   [m2 s-1] default = 1.0E-05</span>
<span id="L1364">                                ! A minimal diffusivity that should always be applied to tracers, especially in</span>
<span id="L1365">                                ! massless layers near the bottom. The default is 0.1*KD.</span>
<span id="L1366">KD_BBL_TR = 0.0                 !   [m2 s-1] default = 0.0</span>
<span id="L1367">                                ! A bottom boundary layer tracer diffusivity that will allow for explicitly</span>
<span id="L1368">                                ! specified bottom fluxes. The entrainment at the bottom is at least</span>
<span id="L1369">                                ! sqrt(Kd_BBL_tr*dt) over the same distance.</span>
<span id="L1370">TRACER_TRIDIAG = False          !   [Boolean] default = False</span>
<span id="L1371">                                ! If true, use the passive tracer tridiagonal solver for T and S</span>
<span id="L1372">MINIMUM_FORCING_DEPTH = 0.001   !   [m] default = 0.001</span>
<span id="L1373">                                ! The smallest depth over which forcing can be applied. This only takes effect</span>
<span id="L1374">                                ! when near-surface layers become thin relative to this scale, in which case the</span>
<span id="L1375">                                ! forcing tendencies scaled down by distributing the forcing over this depth</span>
<span id="L1376">                                ! scale.</span>
<span id="L1377">EVAP_CFL_LIMIT = 0.8            !   [nondim] default = 0.8</span>
<span id="L1378">                                ! The largest fraction of a layer than can be lost to forcing (e.g. evaporation,</span>
<span id="L1379">                                ! sea-ice formation) in one time-step. The unused mass loss is passed down</span>
<span id="L1380">                                ! through the column.</span>
<span id="L1381">DIAG_MLD_DENSITY_DIFF = 0.1     !   [kg/m3] default = 0.1</span>
<span id="L1382">                                ! The density difference used to determine a diagnostic mixed layer depth,</span>
<span id="L1383">                                ! MLD_user, following the definition of Levitus 1982. The MLD is the depth at</span>
<span id="L1384">                                ! which the density is larger than the surface density by the specified amount.</span>
<span id="L1385">DIAG_DEPTH_SUBML_N2 = 50.0      !   [m] default = 50.0</span>
<span id="L1386">                                ! The distance over which to calculate a diagnostic of the stratification at the</span>
<span id="L1387">                                ! base of the mixed layer.</span>
<span id="L1388"></span>
<span id="L1389">! === module MOM_CVMix_KPP ===</span>
<span id="L1390">! This is the MOM wrapper to CVMix:KPP</span>
<span id="L1391">! See http://cvmix.github.io/</span>
<span id="L1392">USE_KPP = False                 !   [Boolean] default = False</span>
<span id="L1393">                                ! If true, turns on the [CVMix] KPP scheme of Large et al., 1994, to calculate</span>
<span id="L1394">                                ! diffusivities and non-local transport in the OBL.</span>
<span id="L1395"></span>
<span id="L1396">! === module MOM_CVMix_conv ===</span>
<span id="L1397">! Parameterization of enhanced mixing due to convection via CVMix</span>
<span id="L1398">USE_CVMix_CONVECTION = False    !   [Boolean] default = False</span>
<span id="L1399">                                ! If true, turns on the enhanced mixing due to convection via CVMix. This scheme</span>
<span id="L1400">                                ! increases diapycnal diffs./viscs. at statically unstable interfaces. Relevant</span>
<span id="L1401">                                ! parameters are contained in the CVMix_CONVECTION% parameter block.</span>
<span id="L1402"></span>
<span id="L1403">! === module MOM_entrain_diffusive ===</span>
<span id="L1404">MAX_ENT_IT = 20                 ! default = 5</span>
<span id="L1405">                                ! The maximum number of iterations that may be used to calculate the interior</span>
<span id="L1406">                                ! diapycnal entrainment.</span>
<span id="L1407">TOLERANCE_ENT = 1.0E-05         !   [m] default = 3.464101615137755E-05</span>
<span id="L1408">                                ! The tolerance with which to solve for entrainment values.</span>
<span id="L1409"></span>
<span id="L1410">! === module MOM_set_diffusivity ===</span>
<span id="L1411">FLUX_RI_MAX = 0.2               !   [nondim] default = 0.2</span>
<span id="L1412">                                ! The flux Richardson number where the stratification is large enough that N2 &gt;</span>
<span id="L1413">                                ! omega2.  The full expression for the Flux Richardson number is usually</span>
<span id="L1414">                                ! FLUX_RI_MAX*N2/(N2+OMEGA2).</span>
<span id="L1415">SET_DIFF_ANSWER_DATE = 99991231 ! default = 99991231</span>
<span id="L1416">                                ! The vintage of the order of arithmetic and expressions in the set diffusivity</span>
<span id="L1417">                                ! calculations.  Values below 20190101 recover the answers from the end of 2018,</span>
<span id="L1418">                                ! while higher values use updated and more robust forms of the same expressions.</span>
<span id="L1419">                                ! Values above 20250301 also use less confusing expressions to set the</span>
<span id="L1420">                                ! bottom-drag generated diffusivity when USE_LOTW_BBL_DIFFUSIVITY is false.</span>
<span id="L1421"></span>
<span id="L1422">! === module MOM_tidal_mixing ===</span>
<span id="L1423">! Vertical Tidal Mixing Parameterization</span>
<span id="L1424">USE_CVMix_TIDAL = False         !   [Boolean] default = False</span>
<span id="L1425">                                ! If true, turns on tidal mixing via CVMix</span>
<span id="L1426">INT_TIDE_DISSIPATION = False    !   [Boolean] default = False</span>
<span id="L1427">                                ! If true, use an internal tidal dissipation scheme to drive diapycnal mixing,</span>
<span id="L1428">                                ! along the lines of St. Laurent et al. (2002) and Simmons et al. (2004).</span>
<span id="L1429">ML_RADIATION = False            !   [Boolean] default = False</span>
<span id="L1430">                                ! If true, allow a fraction of TKE available from wind work to penetrate below</span>
<span id="L1431">                                ! the base of the mixed layer with a vertical decay scale determined by the</span>
<span id="L1432">                                ! minimum of: (1) The depth of the mixed layer, (2) an Ekman length scale.</span>
<span id="L1433">BBL_EFFIC = 0.2                 !   [nondim] default = 0.2</span>
<span id="L1434">                                ! The efficiency with which the energy extracted by bottom drag drives BBL</span>
<span id="L1435">                                ! diffusion.  This is only used if BOTTOMDRAGLAW is true.</span>
<span id="L1436">BBL_MIXING_MAX_DECAY = 200.0    !   [m] default = 200.0</span>
<span id="L1437">                                ! The maximum decay scale for the BBL diffusion, or 0 to allow the mixing to</span>
<span id="L1438">                                ! penetrate as far as stratification and rotation permit.  The default for now</span>
<span id="L1439">                                ! is 200 m. This is only used if BOTTOMDRAGLAW is true.</span>
<span id="L1440">BBL_MIXING_AS_MAX = True        !   [Boolean] default = True</span>
<span id="L1441">                                ! If true, take the maximum of the diffusivity from the BBL mixing and the other</span>
<span id="L1442">                                ! diffusivities. Otherwise, diffusivity from the BBL_mixing is simply added.</span>
<span id="L1443">USE_LOTW_BBL_DIFFUSIVITY = False !   [Boolean] default = False</span>
<span id="L1444">                                ! If true, uses a simple, imprecise but non-coordinate dependent, model of BBL</span>
<span id="L1445">                                ! mixing diffusivity based on Law of the Wall. Otherwise, uses the original BBL</span>
<span id="L1446">                                ! scheme.</span>
<span id="L1447">DRAG_DIFFUSIVITY_ANSWER_DATE = 20250101 ! default = 99991231</span>
<span id="L1448">                                ! The vintage of the order of arithmetic in the drag diffusivity calculations.</span>
<span id="L1449">                                ! Values above 20250301 use less confusing expressions to set the bottom-drag</span>
<span id="L1450">                                ! generated diffusivity when USE_LOTW_BBL_DIFFUSIVITY is false.</span>
<span id="L1451">DZ_BBL_AVG_MIN = 0.0            !   [m] default = 0.0</span>
<span id="L1452">                                ! A minimal distance over which to average to determine the average bottom</span>
<span id="L1453">                                ! boundary layer density.</span>
<span id="L1454">SIMPLE_TKE_TO_KD = False        !   [Boolean] default = False</span>
<span id="L1455">                                ! If true, uses a simple estimate of Kd/TKE that will work for arbitrary</span>
<span id="L1456">                                ! vertical coordinates. If false, calculates Kd/TKE and bounds based on exact</span>
<span id="L1457">                                ! energetics for an isopycnal layer-formulation.</span>
<span id="L1458"></span>
<span id="L1459">! === module MOM_bkgnd_mixing ===</span>
<span id="L1460">! Adding static vertical background mixing coefficients</span>
<span id="L1461">KD = 1.0E-04                    !   [m2 s-1] default = 0.0</span>
<span id="L1462">                                ! The background diapycnal diffusivity of density in the interior. Zero or the</span>
<span id="L1463">                                ! molecular value, ~1e-7 m2 s-1, may be used.</span>
<span id="L1464">KD_MIN = 1.0E-06                !   [m2 s-1] default = 1.0E-06</span>
<span id="L1465">                                ! The minimum diapycnal diffusivity.</span>
<span id="L1466">KD_ML_TOT = 1.0E-04             !   [m2 s-1] default = 1.0E-04</span>
<span id="L1467">                                ! The total diapcynal diffusivity in the surface mixed layer when there is not a</span>
<span id="L1468">                                ! physically based parameterization of mixing in the mixed layer, such as bulk</span>
<span id="L1469">                                ! mixed layer or KPP or ePBL.</span>
<span id="L1470">BRYAN_LEWIS_DIFFUSIVITY = False !   [Boolean] default = False</span>
<span id="L1471">                                ! If true, use a Bryan &amp; Lewis (JGR 1979) like tanh profile of background</span>
<span id="L1472">                                ! diapycnal diffusivity with depth. This is done via CVMix.</span>
<span id="L1473">HORIZ_VARYING_BACKGROUND = False !   [Boolean] default = False</span>
<span id="L1474">                                ! If true, apply vertically uniform, latitude-dependent background diffusivity,</span>
<span id="L1475">                                ! as described in Danabasoglu et al., 2012</span>
<span id="L1476">PRANDTL_BKGND = 1.0             !   [nondim] default = 1.0</span>
<span id="L1477">                                ! Turbulent Prandtl number used to convert vertical background diffusivities</span>
<span id="L1478">                                ! into viscosities.</span>
<span id="L1479">HENYEY_IGW_BACKGROUND = False   !   [Boolean] default = False</span>
<span id="L1480">                                ! If true, use a latitude-dependent scaling for the near surface background</span>
<span id="L1481">                                ! diffusivity, as described in Harrison &amp; Hallberg, JPO 2008.</span>
<span id="L1482">KD_TANH_LAT_FN = False          !   [Boolean] default = False</span>
<span id="L1483">                                ! If true, use a tanh dependence of Kd_sfc on latitude, like CM2.1/CM2M.  There</span>
<span id="L1484">                                ! is no physical justification for this form, and it can not be used with</span>
<span id="L1485">                                ! HENYEY_IGW_BACKGROUND.</span>
<span id="L1486">KD_MAX = -1.0                   !   [m2 s-1] default = -1.0</span>
<span id="L1487">                                ! The maximum permitted increment for the diapycnal diffusivity from TKE-based</span>
<span id="L1488">                                ! parameterizations, or a negative value for no limit.</span>
<span id="L1489">KD_ADD = 0.0                    !   [m2 s-1] default = 0.0</span>
<span id="L1490">                                ! A uniform diapycnal diffusivity that is added everywhere without any filtering</span>
<span id="L1491">                                ! or scaling.</span>
<span id="L1492">USER_CHANGE_DIFFUSIVITY = False !   [Boolean] default = False</span>
<span id="L1493">                                ! If true, call user-defined code to change the diffusivity.</span>
<span id="L1494">DISSIPATION_MIN = 0.0           !   [W m-3] default = 0.0</span>
<span id="L1495">                                ! The minimum dissipation by which to determine a lower bound of Kd (a floor).</span>
<span id="L1496">DISSIPATION_N0 = 0.0            !   [W m-3] default = 0.0</span>
<span id="L1497">                                ! The intercept when N=0 of the N-dependent expression used to set a minimum</span>
<span id="L1498">                                ! dissipation by which to determine a lower bound of Kd (a floor): A in eps_min</span>
<span id="L1499">                                ! = A + B*N.</span>
<span id="L1500">DISSIPATION_N1 = 0.0            !   [J m-3] default = 0.0</span>
<span id="L1501">                                ! The coefficient multiplying N, following Gargett, used to set a minimum</span>
<span id="L1502">                                ! dissipation by which to determine a lower bound of Kd (a floor): B in eps_min</span>
<span id="L1503">                                ! = A + B*N</span>
<span id="L1504">DISSIPATION_KD_MIN = 0.0        !   [m2 s-1] default = 0.0</span>
<span id="L1505">                                ! The minimum vertical diffusivity applied as a floor.</span>
<span id="L1506">DOUBLE_DIFFUSION = False        !   [Boolean] default = False</span>
<span id="L1507">                                ! If true, increase diffusivities for temperature or salinity based on the</span>
<span id="L1508">                                ! double-diffusive parameterization described in Large et al. (1994).</span>
<span id="L1509"></span>
<span id="L1510">! === module MOM_kappa_shear ===</span>
<span id="L1511">! Parameterization of shear-driven turbulence following Jackson, Hallberg and Legg, JPO 2008</span>
<span id="L1512">USE_JACKSON_PARAM = True        !   [Boolean] default = False</span>
<span id="L1513">                                ! If true, use the Jackson-Hallberg-Legg (JPO 2008) shear mixing</span>
<span id="L1514">                                ! parameterization.</span>
<span id="L1515">VERTEX_SHEAR = False            !   [Boolean] default = False</span>
<span id="L1516">                                ! If true, do the calculations of the shear-driven mixing at the cell vertices</span>
<span id="L1517">                                ! (i.e., the vorticity points).</span>
<span id="L1518">VERTEX_SHEAR_THICKNESS_MEAN = False !   [Boolean] default = False</span>
<span id="L1519">                                ! If true, apply thickness weighting to horizontal averagings of diffusivity to</span>
<span id="L1520">                                ! tracer points in the kappa shear solver.</span>
<span id="L1521">RINO_CRIT = 0.25                !   [nondim] default = 0.25</span>
<span id="L1522">                                ! The critical Richardson number for shear mixing.</span>
<span id="L1523">SHEARMIX_RATE = 0.089           !   [nondim] default = 0.089</span>
<span id="L1524">                                ! A nondimensional rate scale for shear-driven entrainment. Jackson et al find</span>
<span id="L1525">                                ! values in the range of 0.085-0.089.</span>
<span id="L1526">MAX_RINO_IT = 25                !   [nondim] default = 50</span>
<span id="L1527">                                ! The maximum number of iterations that may be used to estimate the Richardson</span>
<span id="L1528">                                ! number driven mixing.</span>
<span id="L1529">KD_KAPPA_SHEAR_0 = 1.0E-04      !   [m2 s-1] default = 1.0E-04</span>
<span id="L1530">                                ! The background diffusivity that is used to smooth the density and shear</span>
<span id="L1531">                                ! profiles before solving for the diffusivities.  The default is the greater of</span>
<span id="L1532">                                ! KD and 1e-7 m2 s-1.</span>
<span id="L1533">KD_SEED_KAPPA_SHEAR = 1.0       !   [m2 s-1] default = 1.0</span>
<span id="L1534">                                ! A moderately large seed value of diapycnal diffusivity that is used as a</span>
<span id="L1535">                                ! starting turbulent diffusivity in the iterations to find an energetically</span>
<span id="L1536">                                ! constrained solution for the shear-driven diffusivity.</span>
<span id="L1537">KD_TRUNC_KAPPA_SHEAR = 1.0E-06  !   [m2 s-1] default = 1.0E-06</span>
<span id="L1538">                                ! The value of shear-driven diffusivity that is considered negligible and is</span>
<span id="L1539">                                ! rounded down to 0. The default is 1% of KD_KAPPA_SHEAR_0.</span>
<span id="L1540">FRI_CURVATURE = -0.97           !   [nondim] default = -0.97</span>
<span id="L1541">                                ! The nondimensional curvature of the function of the Richardson number in the</span>
<span id="L1542">                                ! kappa source term in the Jackson et al. scheme.</span>
<span id="L1543">TKE_N_DECAY_CONST = 0.24        !   [nondim] default = 0.24</span>
<span id="L1544">                                ! The coefficient for the decay of TKE due to stratification (i.e. proportional</span>
<span id="L1545">                                ! to N*tke). The values found by Jackson et al. are 0.24-0.28.</span>
<span id="L1546">TKE_SHEAR_DECAY_CONST = 0.14    !   [nondim] default = 0.14</span>
<span id="L1547">                                ! The coefficient for the decay of TKE due to shear (i.e. proportional to</span>
<span id="L1548">                                ! |S|*tke). The values found by Jackson et al. are 0.14-0.12.</span>
<span id="L1549">KAPPA_BUOY_SCALE_COEF = 0.82    !   [nondim] default = 0.82</span>
<span id="L1550">                                ! The coefficient for the buoyancy length scale in the kappa equation.  The</span>
<span id="L1551">                                ! values found by Jackson et al. are in the range of 0.81-0.86.</span>
<span id="L1552">KAPPA_N_OVER_S_SCALE_COEF2 = 0.0 !   [nondim] default = 0.0</span>
<span id="L1553">                                ! The square of the ratio of the coefficients of the buoyancy and shear scales</span>
<span id="L1554">                                ! in the diffusivity equation, Set this to 0 (the default) to eliminate the</span>
<span id="L1555">                                ! shear scale. This is only used if USE_JACKSON_PARAM is true.</span>
<span id="L1556">LZ_RESCALE = 1.0                !   [nondim] default = 1.0</span>
<span id="L1557">                                ! A coefficient to rescale the distance to the nearest solid boundary. This</span>
<span id="L1558">                                ! adjustment is to account for regions where 3 dimensional turbulence prevents</span>
<span id="L1559">                                ! the growth of shear instabilities [nondim].</span>
<span id="L1560">KAPPA_SHEAR_TOL_ERR = 0.1       !   [nondim] default = 0.1</span>
<span id="L1561">                                ! The fractional error in kappa that is tolerated. Iteration stops when changes</span>
<span id="L1562">                                ! between subsequent iterations are smaller than this everywhere in a column.</span>
<span id="L1563">                                ! The peak diffusivities usually converge most rapidly, and have much smaller</span>
<span id="L1564">                                ! errors than this.</span>
<span id="L1565">TKE_BACKGROUND = 0.0            !   [m2 s-2] default = 0.0</span>
<span id="L1566">                                ! A background level of TKE used in the first iteration of the kappa equation.</span>
<span id="L1567">                                ! TKE_BACKGROUND could be 0.</span>
<span id="L1568">KAPPA_SHEAR_ELIM_MASSLESS = True !   [Boolean] default = True</span>
<span id="L1569">                                ! If true, massless layers are merged with neighboring massive layers in this</span>
<span id="L1570">                                ! calculation.  The default is true and I can think of no good reason why it</span>
<span id="L1571">                                ! should be false. This is only used if USE_JACKSON_PARAM is true.</span>
<span id="L1572">MAX_KAPPA_SHEAR_IT = 13         ! default = 13</span>
<span id="L1573">                                ! The maximum number of iterations that may be used to estimate the</span>
<span id="L1574">                                ! time-averaged diffusivity.</span>
<span id="L1575">PRANDTL_TURB = 0.0              !   [nondim] default = 1.0</span>
<span id="L1576">                                ! The turbulent Prandtl number applied to shear instability.</span>
<span id="L1577">KAPPA_SHEAR_MAX_KAP_SRC_CHG = 10.0 !   [nondim] default = 10.0</span>
<span id="L1578">                                ! The maximum permitted increase in the kappa source within an iteration</span>
<span id="L1579">                                ! relative to the local source; this must be greater than 1.  The lower limit</span>
<span id="L1580">                                ! for the permitted fractional decrease is (1 - 0.5/kappa_src_max_chg).  These</span>
<span id="L1581">                                ! limits could perhaps be made dynamic with an improved iterative solver.</span>
<span id="L1582">KAPPA_SHEAR_ITER_BUG = False    !   [Boolean] default = False</span>
<span id="L1583">                                ! If true, use an older, dimensionally inconsistent estimate of the derivative</span>
<span id="L1584">                                ! of diffusivity with energy in the Newton&#x27;s method iteration.  The bug causes</span>
<span id="L1585">                                ! undercorrections when dz &gt; 1 m.</span>
<span id="L1586">KAPPA_SHEAR_ALL_LAYER_TKE_BUG = False !   [Boolean] default = False</span>
<span id="L1587">                                ! If true, report back the latest estimate of TKE instead of the time average</span>
<span id="L1588">                                ! TKE when there is mass in all layers.  Otherwise always report the time</span>
<span id="L1589">                                ! averaged TKE, as is currently done when there are some massless layers.</span>
<span id="L1590">USE_RESTRICTIVE_TOLERANCE_CHECK = False !   [Boolean] default = False</span>
<span id="L1591">                                ! If true, uses the more restrictive tolerance check to determine if a timestep</span>
<span id="L1592">                                ! is acceptable for the KS_it outer iteration loop.  False uses the original</span>
<span id="L1593">                                ! less restrictive check.</span>
<span id="L1594"></span>
<span id="L1595">! === module MOM_CVMix_shear ===</span>
<span id="L1596">! Parameterization of shear-driven turbulence via CVMix (various options)</span>
<span id="L1597">USE_LMD94 = False               !   [Boolean] default = False</span>
<span id="L1598">                                ! If true, use the Large-McWilliams-Doney (JGR 1994) shear mixing</span>
<span id="L1599">                                ! parameterization.</span>
<span id="L1600">USE_PP81 = False                !   [Boolean] default = False</span>
<span id="L1601">                                ! If true, use the Pacanowski and Philander (JPO 1981) shear mixing</span>
<span id="L1602">                                ! parameterization.</span>
<span id="L1603"></span>
<span id="L1604">! === module MOM_CVMix_ddiff ===</span>
<span id="L1605">! Parameterization of mixing due to double diffusion processes via CVMix</span>
<span id="L1606">USE_CVMIX_DDIFF = False         !   [Boolean] default = False</span>
<span id="L1607">                                ! If true, turns on double diffusive processes via CVMix. Note that double</span>
<span id="L1608">                                ! diffusive processes on viscosity are ignored in CVMix, see</span>
<span id="L1609">                                ! http://cvmix.github.io/ for justification.</span>
<span id="L1610"></span>
<span id="L1611">! === module MOM_diabatic_aux ===</span>
<span id="L1612">! The following parameters are used for auxiliary diabatic processes.</span>
<span id="L1613">DO_BRINE_PLUME = False          !   [Boolean] default = False</span>
<span id="L1614">                                ! If true, use a brine plume parameterization from Nguyen et al., 2009.</span>
<span id="L1615"></span>
<span id="L1616">! === module MOM_regularize_layers ===</span>
<span id="L1617">REGULARIZE_SURFACE_LAYERS = False !   [Boolean] default = False</span>
<span id="L1618">                                ! If defined, vertically restructure the near-surface layers when they have too</span>
<span id="L1619">                                ! much lateral variations to allow for sensible lateral barotropic transports.</span>
<span id="L1620"></span>
<span id="L1621">! === module MOM_tracer_advect ===</span>
<span id="L1622">TRACER_ADVECTION_SCHEME = &quot;PLM&quot; ! default = &quot;PLM&quot;</span>
<span id="L1623">                                ! The horizontal transport scheme for tracers:</span>
<span id="L1624">                                !   PLM    - Piecewise Linear Method</span>
<span id="L1625">                                !   PPM:H3 - Piecewise Parabolic Method (Huyhn 3rd order)</span>
<span id="L1626">                                !   PPM    - Piecewise Parabolic Method (Colella-Woodward)</span>
<span id="L1627"></span>
<span id="L1628">! === module MOM_tracer_hor_diff ===</span>
<span id="L1629">KHTR = 0.0                      !   [m2 s-1] default = 0.0</span>
<span id="L1630">                                ! The background along-isopycnal tracer diffusivity.</span>
<span id="L1631">KHTR_MIN = 0.0                  !   [m2 s-1] default = 0.0</span>
<span id="L1632">                                ! The minimum along-isopycnal tracer diffusivity.</span>
<span id="L1633">KHTR_MAX = 0.0                  !   [m2 s-1] default = 0.0</span>
<span id="L1634">                                ! The maximum along-isopycnal tracer diffusivity. Set to a positive value to</span>
<span id="L1635">                                ! activate.</span>
<span id="L1636">KHTR_PASSIVITY_COEFF = 0.0      !   [nondim] default = 0.0</span>
<span id="L1637">                                ! The coefficient that scales deformation radius over grid-spacing in passivity,</span>
<span id="L1638">                                ! where passivity is the ratio between along isopycnal mixing of tracers to</span>
<span id="L1639">                                ! thickness mixing. A non-zero value enables this parameterization.</span>
<span id="L1640">KHTR_PASSIVITY_MIN = 0.5        !   [nondim] default = 0.5</span>
<span id="L1641">                                ! The minimum passivity which is the ratio between along isopycnal mixing of</span>
<span id="L1642">                                ! tracers to thickness mixing.</span>
<span id="L1643">DIFFUSE_ML_TO_INTERIOR = False  !   [Boolean] default = False</span>
<span id="L1644">                                ! If true, enable epipycnal mixing between the surface boundary layer and the</span>
<span id="L1645">                                ! interior.</span>
<span id="L1646">CHECK_DIFFUSIVE_CFL = False     !   [Boolean] default = False</span>
<span id="L1647">                                ! If true, use enough iterations the diffusion to ensure that the diffusive</span>
<span id="L1648">                                ! equivalent of the CFL limit is not violated.  If false, always use the greater</span>
<span id="L1649">                                ! of 1 or MAX_TR_DIFFUSION_CFL iteration.</span>
<span id="L1650">MAX_TR_DIFFUSION_CFL = -1.0     !   [nondim] default = -1.0</span>
<span id="L1651">                                ! If positive, locally limit the along-isopycnal tracer diffusivity to keep the</span>
<span id="L1652">                                ! diffusive CFL locally at or below this value.  The number of diffusive</span>
<span id="L1653">                                ! iterations is often this value or the next greater integer.</span>
<span id="L1654">RECALC_NEUTRAL_SURF = False     !   [Boolean] default = False</span>
<span id="L1655">                                ! If true, then recalculate the neutral surfaces if the</span>
<span id="L1656">                                ! diffusive CFL is exceeded. If false, assume that the</span>
<span id="L1657">                                ! positions of the surfaces do not change</span>
<span id="L1658"></span>
<span id="L1659">! === module MOM_neutral_diffusion ===</span>
<span id="L1660">! This module implements neutral diffusion of tracers</span>
<span id="L1661">USE_NEUTRAL_DIFFUSION = False   !   [Boolean] default = False</span>
<span id="L1662">                                ! If true, enables the neutral diffusion module.</span>
<span id="L1663"></span>
<span id="L1664">! === module MOM_hor_bnd_diffusion ===</span>
<span id="L1665">! This module implements horizontal diffusion of tracers near boundaries</span>
<span id="L1666">USE_HORIZONTAL_BOUNDARY_DIFFUSION = False !   [Boolean] default = False</span>
<span id="L1667">                                ! If true, enables the horizontal boundary tracer&#x27;s diffusion module.</span>
<span id="L1668">OBSOLETE_DIAGNOSTIC_IS_FATAL = True !   [Boolean] default = True</span>
<span id="L1669">                                ! If an obsolete diagnostic variable appears in the diag_table, cause a FATAL</span>
<span id="L1670">                                ! error rather than issue a WARNING.</span>
<span id="L1671"></span>
<span id="L1672">! === module MOM_sum_output ===</span>
<span id="L1673">CALCULATE_APE = True            !   [Boolean] default = True</span>
<span id="L1674">                                ! If true, calculate the available potential energy of the interfaces.  Setting</span>
<span id="L1675">                                ! this to false reduces the memory footprint of high-PE-count models</span>
<span id="L1676">                                ! dramatically.</span>
<span id="L1677">WRITE_STOCKS = True             !   [Boolean] default = True</span>
<span id="L1678">                                ! If true, write the integrated tracer amounts to stdout when the energy files</span>
<span id="L1679">                                ! are written.</span>
<span id="L1680">MAXTRUNC = 0                    !   [truncations save_interval-1] default = 0</span>
<span id="L1681">                                ! The run will be stopped, and the day set to a very large value if the velocity</span>
<span id="L1682">                                ! is truncated more than MAXTRUNC times between energy saves.  Set MAXTRUNC to 0</span>
<span id="L1683">                                ! to stop if there is any truncation of velocities.</span>
<span id="L1684">MAX_ENERGY = 0.0                !   [m2 s-2] default = 0.0</span>
<span id="L1685">                                ! The maximum permitted average energy per unit mass; the model will be stopped</span>
<span id="L1686">                                ! if there is more energy than this.  If zero or negative, this is set to</span>
<span id="L1687">                                ! 10*MAXVEL^2.</span>
<span id="L1688">MAXVEL = 10.0                   !   [m s-1] default = 3.0E+08</span>
<span id="L1689">                                ! The maximum velocity allowed before the velocity components are truncated.</span>
<span id="L1690">ENERGYFILE = &quot;ocean.stats&quot;      ! default = &quot;ocean.stats&quot;</span>
<span id="L1691">                                ! The file to use to write the energies and globally summed diagnostics.</span>
<span id="L1692">DATE_STAMPED_STDOUT = True      !   [Boolean] default = True</span>
<span id="L1693">                                ! If true, use dates (not times) in messages to stdout</span>
<span id="L1694">ISO_DATE_STAMPED_STDOUT = False !   [Boolean] default = False</span>
<span id="L1695">                                ! If true, use ISO formatted dates in messages to stdout</span>
<span id="L1696">TIMEUNIT = 8.64E+04             !   [s] default = 8.64E+04</span>
<span id="L1697">                                ! The time unit in seconds a number of input fields</span>
<span id="L1698">READ_DEPTH_LIST = False         !   [Boolean] default = False</span>
<span id="L1699">                                ! Read the depth list from a file if it exists or create that file otherwise.</span>
<span id="L1700">DEPTH_LIST_MIN_INC = 1.0E-10    !   [m] default = 1.0E-10</span>
<span id="L1701">                                ! The minimum increment between the depths of the entries in the depth-list</span>
<span id="L1702">                                ! file.</span>
<span id="L1703">ENERGYSAVEDAYS = 1.0            !   [days] default = 1.0</span>
<span id="L1704">                                ! The interval in units of TIMEUNIT between saves of the energies of the run and</span>
<span id="L1705">                                ! other globally summed diagnostics.</span>
<span id="L1706">ENERGYSAVEDAYS_GEOMETRIC = 0.0  !   [days] default = 0.0</span>
<span id="L1707">                                ! The starting interval in units of TIMEUNIT for the first call to save the</span>
<span id="L1708">                                ! energies of the run and other globally summed diagnostics. The interval</span>
<span id="L1709">                                ! increases by a factor of 2. after each call to write_energy.</span>
<span id="L1710"></span>
<span id="L1711">! === module ocean_stochastics_init ===</span>
<span id="L1712">DO_SPPT = False                 !   [Boolean] default = False</span>
<span id="L1713">                                ! If true, then stochastically perturb the thermodynamic tendencies of T,S, and</span>
<span id="L1714">                                ! h.  Amplitude and correlations are controlled by the nam_stoch namelist in the</span>
<span id="L1715">                                ! UFS model only.</span>
<span id="L1716">DO_SKEB = False                 !   [Boolean] default = False</span>
<span id="L1717">                                ! If true, then stochastically perturb the currents using the stochastic kinetic</span>
<span id="L1718">                                ! energy backscatter scheme.</span>
<span id="L1719">PERT_EPBL = False               !   [Boolean] default = False</span>
<span id="L1720">                                ! If true, then stochastically perturb the kinetic energy production and</span>
<span id="L1721">                                ! dissipation terms.  Amplitude and correlations are controlled by the nam_stoch</span>
<span id="L1722">                                ! namelist in the UFS model only.</span>
<span id="L1723">STOCHASTICS_ANSWER_DATE = 20250101 ! default = 20250101</span>
<span id="L1724">                                ! The vintage of the order of arithmetic in the stochastics calculations.</span>
<span id="L1725">                                ! Values below 20250701 recover the answers from early in 2025, while higher</span>
<span id="L1726">                                ! values use expressions that have been refactored for rotational symmetry.</span>
<span id="L1727"></span>
<span id="L1728">! === module MOM_surface_forcing ===</span>
<span id="L1729">VARIABLE_WINDS = False          !   [Boolean] default = True</span>
<span id="L1730">                                ! If true, the winds vary in time after the initialization.</span>
<span id="L1731">VARIABLE_BUOYFORCE = False      !   [Boolean] default = True</span>
<span id="L1732">                                ! If true, the buoyancy forcing varies in time after the initialization of the</span>
<span id="L1733">                                ! model.</span>
<span id="L1734">BUOY_CONFIG = &quot;zero&quot;            ! default = &quot;zero&quot;</span>
<span id="L1735">                                ! The character string that indicates how buoyancy forcing is specified.  Valid</span>
<span id="L1736">                                ! options include (file), (data_override), (zero), (const), (linear), (MESO),</span>
<span id="L1737">                                ! (SCM_CVmix_tests), (BFB), (dumbbell), (USER) and (NONE).</span>
<span id="L1738">WIND_CONFIG = &quot;zero&quot;            ! default = &quot;zero&quot;</span>
<span id="L1739">                                ! The character string that indicates how wind forcing is specified.  Valid</span>
<span id="L1740">                                ! options include (file), (data_override), (2gyre), (1gyre), (gyres), (zero),</span>
<span id="L1741">                                ! (const), (Neverworld), (scurves), (ideal_hurr), (SCM_CVmix_tests) and (USER).</span>
<span id="L1742">RESTOREBUOY = False             !   [Boolean] default = False</span>
<span id="L1743">                                ! If true, the buoyancy fluxes drive the model back toward some specified</span>
<span id="L1744">                                ! surface state with a rate given by FLUXCONST.</span>
<span id="L1745">LATENT_HEAT_FUSION = 3.34E+05   !   [J/kg] default = 3.34E+05</span>
<span id="L1746">                                ! The latent heat of fusion.</span>
<span id="L1747">LATENT_HEAT_VAPORIZATION = 2.5E+06 !   [J/kg] default = 2.5E+06</span>
<span id="L1748">                                ! The latent heat of fusion.</span>
<span id="L1749">GUST_CONST = 0.0                !   [Pa] default = 0.0</span>
<span id="L1750">                                ! The background gustiness in the winds.</span>
<span id="L1751">USTAR_GUSTLESS_BUG = False      !   [Boolean] default = False</span>
<span id="L1752">                                ! If true include a bug in the time-averaging of the gustless wind friction</span>
<span id="L1753">                                ! velocity</span>
<span id="L1754">READ_GUST_2D = False            !   [Boolean] default = False</span>
<span id="L1755">                                ! If true, use a 2-dimensional gustiness supplied from an input file</span>
<span id="L1756"></span>
<span id="L1757">! === module MOM_restart ===</span>
<span id="L1758">USE_WAVES = False               !   [Boolean] default = False</span>
<span id="L1759">                                ! If true, enables surface wave modules.</span>
<span id="L1760"></span>
<span id="L1761">! === module MOM_main (MOM_driver) ===</span>
<span id="L1762">DT_FORCING = 8.64E+04           !   [s] default = 1200.0</span>
<span id="L1763">                                ! The time step for changing forcing, coupling with other components, or</span>
<span id="L1764">                                ! potentially writing certain diagnostics. The default value is given by DT.</span>
<span id="L1765">DAYMAX = 2.0                    !   [days]</span>
<span id="L1766">                                ! The final time of the whole simulation, in units of TIMEUNIT seconds.  This</span>
<span id="L1767">                                ! also sets the potential end time of the present run segment if the end time is</span>
<span id="L1768">                                ! not set via ocean_solo_nml in input.nml.</span>
<span id="L1769">SINGLE_STEPPING_CALL = True     !   [Boolean] default = True</span>
<span id="L1770">                                ! If true, advance the state of MOM with a single step including both dynamics</span>
<span id="L1771">                                ! and thermodynamics.  If false the two phases are advanced with separate calls.</span>
<span id="L1772">RESTART_CONTROL = 3             ! default = 1</span>
<span id="L1773">                                ! An integer whose bits encode which restart files are written. Add 2 (bit 1)</span>
<span id="L1774">                                ! for a time-stamped file, and odd (bit 0) for a non-time-stamped file. A</span>
<span id="L1775">                                ! non-time-stamped restart file is saved at the end of the run segment for any</span>
<span id="L1776">                                ! non-negative value.</span>
<span id="L1777">RESTINT = 110.0                 !   [days] default = 0.0</span>
<span id="L1778">                                ! The interval between saves of the restart file in units of TIMEUNIT.  Use 0</span>
<span id="L1779">                                ! (the default) to not save incremental restart files at all.</span>
<span id="L1780">WRITE_CPU_STEPS = 1000          ! default = 1000</span>
<span id="L1781">                                ! The number of coupled timesteps between writing the cpu time. If this is not</span>
<span id="L1782">                                ! positive, do not check cpu time, and the segment run-length can not be set via</span>
<span id="L1783">                                ! an elapsed CPU time.</span>
<span id="L1784"></span>
<span id="L1785">! === module MOM_write_cputime ===</span>
<span id="L1786">MAXCPU = 2.88E+04               !   [wall-clock seconds] default = -1.0</span>
<span id="L1787">                                ! The maximum amount of cpu time per processor for which MOM should run before</span>
<span id="L1788">                                ! saving a restart file and quitting with a return value that indicates that a</span>
<span id="L1789">                                ! further run is required to complete the simulation. If automatic restarts are</span>
<span id="L1790">                                ! not desired, use a negative value for MAXCPU.  MAXCPU has units of wall-clock</span>
<span id="L1791">                                ! seconds, so the actual CPU time used is larger by a factor of the number of</span>
<span id="L1792">                                ! processors used.</span>
<span id="L1793">CPU_TIME_FILE = &quot;CPU_stats&quot;     ! default = &quot;CPU_stats&quot;</span>
<span id="L1794">                                ! The file into which CPU time is written.</span>
<span id="L1795"></span>
<span id="L1796">! === module MOM_file_parser ===</span>
<span id="L1797">SEND_LOG_TO_STDOUT = False      !   [Boolean] default = False</span>
<span id="L1798">                                ! If true, all log messages are also sent to stdout.</span>
<span id="L1799">DOCUMENT_FILE = &quot;MOM_parameter_doc&quot; ! default = &quot;MOM_parameter_doc&quot;</span>
<span id="L1800">                                ! The basename for files where run-time parameters, their settings, units and</span>
<span id="L1801">                                ! defaults are documented. Blank will disable all parameter documentation.</span>
<span id="L1802">COMPLETE_DOCUMENTATION = True   !   [Boolean] default = True</span>
<span id="L1803">                                ! If true, all run-time parameters are documented in MOM_parameter_doc.all .</span>
<span id="L1804">MINIMAL_DOCUMENTATION = True    !   [Boolean] default = True</span>
<span id="L1805">                                ! If true, non-default run-time parameters are documented in</span>
<span id="L1806">                                ! MOM_parameter_doc.short .</span>
</pre>
