---
search:
  exclude: true
---

# circle_obcs: MOM_parameter_doc.all

Every MOM6 parameter of the tested run of [circle_obcs](../mom6examples/circle_obcs.md), as MOM6 wrote it to `MOM_parameter_doc.all` in the run's output folder. Line numbers match the file.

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
<span id="L62">DT = 120.0                      !   [s]</span>
<span id="L63">                                ! The (baroclinic) dynamics time step.  The time-step that is actually used will</span>
<span id="L64">                                ! be an integer fraction of the forcing time-step (DT_FORCING in ocean-only mode</span>
<span id="L65">                                ! or the coupling timestep in coupled mode.)</span>
<span id="L66">DT_THERM = 120.0                !   [s] default = 120.0</span>
<span id="L67">                                ! The thermodynamic time step. Ideally DT_THERM should be an integer multiple of</span>
<span id="L68">                                ! DT and of DT_TRACER_ADVECT and less than the forcing or coupling time-step.</span>
<span id="L69">                                ! However, if THERMO_SPANS_COUPLING is true, DT_THERM can be an integer multiple</span>
<span id="L70">                                ! of the coupling timestep. By default DT_THERM is set to DT.</span>
<span id="L71">THERMO_SPANS_COUPLING = False   !   [Boolean] default = False</span>
<span id="L72">                                ! If true, the MOM will take thermodynamic timesteps that can be longer than the</span>
<span id="L73">                                ! coupling timestep. The actual thermodynamic timestep that is used in this case</span>
<span id="L74">                                ! is the largest integer multiple of the coupling timestep that is less than or</span>
<span id="L75">                                ! equal to DT_THERM.</span>
<span id="L76">DT_TRACER_ADVECT = 120.0        !   [s] default = 120.0</span>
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
<span id="L87">THICKNESSDIFFUSE = False        !   [Boolean] default = False</span>
<span id="L88">                                ! If true, isopycnal surfaces are diffused with a Laplacian coefficient of KHTH.</span>
<span id="L89">APPLY_INTERFACE_FILTER = False  !   [Boolean] default = False</span>
<span id="L90">                                ! If true, model interface heights are subjected to a grid-scale dependent</span>
<span id="L91">                                ! spatial smoothing, often with biharmonic filter.</span>
<span id="L92">HMIX_SFC_PROP = 1.0             !   [m] default = 1.0</span>
<span id="L93">                                ! If BULKMIXEDLAYER is false, HMIX_SFC_PROP is the depth over which to average</span>
<span id="L94">                                ! to find surface properties like SST and SSS or density (but not surface</span>
<span id="L95">                                ! velocities).</span>
<span id="L96">HMIX_UV_SFC_PROP = 0.0          !   [m] default = 0.0</span>
<span id="L97">                                ! If BULKMIXEDLAYER is false, HMIX_UV_SFC_PROP is the depth over which to</span>
<span id="L98">                                ! average to find surface flow properties, SSU, SSV. A non-positive value</span>
<span id="L99">                                ! indicates no averaging.</span>
<span id="L100">HFREEZE = -1.0                  !   [m] default = -1.0</span>
<span id="L101">                                ! If HFREEZE &gt; 0, melt potential will be computed. The actual depth over which</span>
<span id="L102">                                ! melt potential is computed will be min(HFREEZE, OBLD), where OBLD is the</span>
<span id="L103">                                ! boundary layer depth. If HFREEZE &lt;= 0 (default), melt potential will not be</span>
<span id="L104">                                ! computed.</span>
<span id="L105">INTERPOLATE_P_SURF = False      !   [Boolean] default = False</span>
<span id="L106">                                ! If true, linearly interpolate the surface pressure over the coupling time</span>
<span id="L107">                                ! step, using the specified value at the end of the step.</span>
<span id="L108">DTBT_RESET_PERIOD = -1.0        !   [s] default = 120.0</span>
<span id="L109">                                ! The period between recalculations of DTBT (if DTBT &lt;= 0). If DTBT_RESET_PERIOD</span>
<span id="L110">                                ! is negative, DTBT is set based only on information available at</span>
<span id="L111">                                ! initialization.  If 0, DTBT will be set every dynamics time step. Values</span>
<span id="L112">                                ! between 0 and DT are treated as 0.  The default is set by DT_THERM. This is</span>
<span id="L113">                                ! only used if SPLIT is true.</span>
<span id="L114">FIRST_DIRECTION = 0             ! default = 0</span>
<span id="L115">                                ! An integer that indicates which direction goes first in parts of the code that</span>
<span id="L116">                                ! use directionally split updates, with even numbers (or 0) used for x- first</span>
<span id="L117">                                ! and odd numbers used for y-first.</span>
<span id="L118">ALTERNATE_FIRST_DIRECTION = False !   [Boolean] default = False</span>
<span id="L119">                                ! If true, after every dynamic timestep alternate whether the x- or y- direction</span>
<span id="L120">                                ! updates occur first in directionally split parts of the calculation. If this</span>
<span id="L121">                                ! is true, FIRST_DIRECTION applies at the start of a new run or if the next</span>
<span id="L122">                                ! first direction can not be found in the restart file.</span>
<span id="L123">CHECK_BAD_SURFACE_VALS = False  !   [Boolean] default = False</span>
<span id="L124">                                ! If true, check the surface state for ridiculous values.</span>
<span id="L125">DEFAULT_ANSWER_DATE = 99991231  ! default = 99991231</span>
<span id="L126">                                ! This sets the default value for the various _ANSWER_DATE parameters.</span>
<span id="L127">SURFACE_ANSWER_DATE = 99991231  ! default = 99991231</span>
<span id="L128">                                ! The vintage of the expressions for the surface properties.  Values below</span>
<span id="L129">                                ! 20190101 recover the answers from the end of 2018, while higher values use</span>
<span id="L130">                                ! updated and more robust forms of the same expressions.</span>
<span id="L131">SAVE_INITIAL_CONDS = True       !   [Boolean] default = False</span>
<span id="L132">                                ! If true, write the initial conditions to a file given by IC_OUTPUT_FILE.</span>
<span id="L133">IC_OUTPUT_FILE = &quot;GOLD_IC&quot;      ! default = &quot;MOM_IC&quot;</span>
<span id="L134">                                ! The file into which to write the initial conditions.</span>
<span id="L135">WRITE_GEOM = 1                  ! default = 1</span>
<span id="L136">                                ! If =0, never write the geometry and vertical grid files. If =1, write the</span>
<span id="L137">                                ! geometry and vertical grid files only for a new simulation. If =2, always</span>
<span id="L138">                                ! write the geometry and vertical grid files. Other values are invalid.</span>
<span id="L139">GEOM_FILE = &quot;ocean_geometry&quot;    ! default = &quot;ocean_geometry&quot;</span>
<span id="L140">                                ! The file into which to write the ocean geometry.</span>
<span id="L141">USE_DBCLIENT = False            !   [Boolean] default = False</span>
<span id="L142">                                ! If true, initialize a client to a remote database that can be used for online</span>
<span id="L143">                                ! analysis and machine-learning inference.</span>
<span id="L144">ICE_SHELF = False               !   [Boolean] default = False</span>
<span id="L145">                                ! If true, enables the ice shelf model.</span>
<span id="L146">USE_PARTICLES = False           !   [Boolean] default = False</span>
<span id="L147">                                ! If true, use the particles package.</span>
<span id="L148">ENSEMBLE_OCEAN = False          !   [Boolean] default = False</span>
<span id="L149">                                ! If False, The model is being run in serial mode as a single realization. If</span>
<span id="L150">                                ! True, The current model realization is part of a larger ensemble and at the</span>
<span id="L151">                                ! end of step MOM, we will perform a gather of the ensemble members for</span>
<span id="L152">                                ! statistical evaluation and/or data assimilation.</span>
<span id="L153">HOMOGENIZE_FORCINGS = False     !   [Boolean] default = False</span>
<span id="L154">                                ! If True, homogenize the forces and fluxes.</span>
<span id="L155"></span>
<span id="L156">! === module MOM_domains ===</span>
<span id="L157">REENTRANT_X = False             !   [Boolean] default = True</span>
<span id="L158">                                ! If true, the domain is zonally reentrant.</span>
<span id="L159">REENTRANT_Y = False             !   [Boolean] default = False</span>
<span id="L160">                                ! If true, the domain is meridionally reentrant.</span>
<span id="L161">TRIPOLAR_N = False              !   [Boolean] default = False</span>
<span id="L162">                                ! Use tripolar connectivity at the northern edge of the domain.  With</span>
<span id="L163">                                ! TRIPOLAR_N, NIGLOBAL must be even.</span>
<span id="L164">NIGLOBAL = 25                   !</span>
<span id="L165">                                ! The total number of thickness grid points in the x-direction in the physical</span>
<span id="L166">                                ! domain. With STATIC_MEMORY_ this is set in MOM_memory.h at compile time.</span>
<span id="L167">NJGLOBAL = 25                   !</span>
<span id="L168">                                ! The total number of thickness grid points in the y-direction in the physical</span>
<span id="L169">                                ! domain. With STATIC_MEMORY_ this is set in MOM_memory.h at compile time.</span>
<span id="L170">NIHALO = 4                      ! default = 4</span>
<span id="L171">                                ! The number of halo points on each side in the x-direction.  How this is set</span>
<span id="L172">                                ! varies with the calling component and static or dynamic memory configuration.</span>
<span id="L173">NJHALO = 4                      ! default = 4</span>
<span id="L174">                                ! The number of halo points on each side in the y-direction.  How this is set</span>
<span id="L175">                                ! varies with the calling component and static or dynamic memory configuration.</span>
<span id="L176"></span>
<span id="L177">! === module MOM_hor_index ===</span>
<span id="L178">! Sets the horizontal array index types.</span>
<span id="L179"></span>
<span id="L180">! === module MOM_grid ===</span>
<span id="L181">! Parameters providing information about the lateral grid.</span>
<span id="L182">REFERENCE_HEIGHT = 0.0          !   [m] default = 0.0</span>
<span id="L183">                                ! A reference value for geometric height fields, such as bathyT.</span>
<span id="L184"></span>
<span id="L185">! === module MOM_grid_init ===</span>
<span id="L186">GRID_CONFIG = &quot;cartesian&quot;       !</span>
<span id="L187">                                ! A character string that determines the method for defining the horizontal</span>
<span id="L188">                                ! grid.  Current options are:</span>
<span id="L189">                                !     mosaic - read the grid from a mosaic (supergrid)</span>
<span id="L190">                                !              file set by GRID_FILE.</span>
<span id="L191">                                !     cartesian - use a (flat) Cartesian grid.</span>
<span id="L192">                                !     spherical - use a simple spherical grid.</span>
<span id="L193">                                !     mercator - use a Mercator spherical grid.</span>
<span id="L194">AXIS_UNITS = &quot;k&quot;                ! default = &quot;degrees&quot;</span>
<span id="L195">                                ! The units for the Cartesian axes. Valid entries are:</span>
<span id="L196">                                !     degrees - degrees of latitude and longitude</span>
<span id="L197">                                !     m or meter(s) - meters</span>
<span id="L198">                                !     k or km or kilometer(s) - kilometers</span>
<span id="L199">SOUTHLAT = 0.0                  !   [km]</span>
<span id="L200">                                ! The southern latitude of the domain or the equivalent starting value for the</span>
<span id="L201">                                ! y-axis.</span>
<span id="L202">LENLAT = 100.0                  !   [km]</span>
<span id="L203">                                ! The latitudinal or y-direction length of the domain.</span>
<span id="L204">WESTLON = 0.0                   !   [km] default = 0.0</span>
<span id="L205">                                ! The western longitude of the domain or the equivalent starting value for the</span>
<span id="L206">                                ! x-axis.</span>
<span id="L207">LENLON = 100.0                  !   [km]</span>
<span id="L208">                                ! The longitudinal or x-direction length of the domain.</span>
<span id="L209">RAD_EARTH = 6.378E+06           !   [m] default = 6.378E+06</span>
<span id="L210">                                ! The radius of the Earth.</span>
<span id="L211">READ_MEAN_SEA_LEVEL = False     !   [Boolean] default = False</span>
<span id="L212">                                ! If true, use a 2D map for time mean sea level, which is used to calculate time</span>
<span id="L213">                                ! mean ocean total thickness.</span>
<span id="L214">TOPO_CONFIG = &quot;flat&quot;            !</span>
<span id="L215">                                ! This specifies how bathymetry is specified:</span>
<span id="L216">                                !     file - read bathymetric information from the file</span>
<span id="L217">                                !       specified by (TOPO_FILE).</span>
<span id="L218">                                !     flat - flat bottom set to MAXIMUM_DEPTH.</span>
<span id="L219">                                !     bowl - an analytically specified bowl-shaped basin</span>
<span id="L220">                                !       ranging between MAXIMUM_DEPTH and MINIMUM_DEPTH.</span>
<span id="L221">                                !     spoon - a similar shape to &#x27;bowl&#x27;, but with an vertical</span>
<span id="L222">                                !       wall at the southern face.</span>
<span id="L223">                                !     halfpipe - a zonally uniform channel with a half-sine</span>
<span id="L224">                                !       profile in the meridional direction.</span>
<span id="L225">                                !     bbuilder - build topography from list of functions.</span>
<span id="L226">                                !     benchmark - use the benchmark test case topography.</span>
<span id="L227">                                !     Neverworld - use the Neverworld test case topography.</span>
<span id="L228">                                !     DOME - use a slope and channel configuration for the</span>
<span id="L229">                                !       DOME sill-overflow test case.</span>
<span id="L230">                                !     ISOMIP - use a slope and channel configuration for the</span>
<span id="L231">                                !       ISOMIP test case.</span>
<span id="L232">                                !     DOME2D - use a shelf and slope configuration for the</span>
<span id="L233">                                !       DOME2D gravity current/overflow test case.</span>
<span id="L234">                                !     Kelvin - flat but with rotated land mask.</span>
<span id="L235">                                !     seamount - Gaussian bump for spontaneous motion test case.</span>
<span id="L236">                                !     dumbbell - Sloshing channel with reservoirs on both ends.</span>
<span id="L237">                                !     shelfwave - exponential slope for shelfwave test case.</span>
<span id="L238">                                !     Phillips - ACC-like idealized topography used in the Phillips config.</span>
<span id="L239">                                !     dense - Denmark Strait-like dense water formation and overflow.</span>
<span id="L240">                                !     USER - call a user modified routine.</span>
<span id="L241">MINIMUM_DEPTH = 1.0             !   [m] default = 0.0</span>
<span id="L242">                                ! The minimum depth of the ocean.</span>
<span id="L243">MAXIMUM_DEPTH = 600.0           !   [m]</span>
<span id="L244">                                ! The maximum depth of the ocean.</span>
<span id="L245"></span>
<span id="L246">! === module MOM_open_boundary ===</span>
<span id="L247">! Controls where open boundaries are located, what kind of boundary condition to impose, and what data to apply,</span>
<span id="L248">! if any.</span>
<span id="L249">OBC_NUMBER_OF_SEGMENTS = 4      ! default = 0</span>
<span id="L250">                                ! The number of open boundary segments.</span>
<span id="L251">OBC_VORTICITY_CONFIG = &quot;freeslip&quot; ! default = &quot;freeslip&quot;</span>
<span id="L252">                                ! Configuration for relative vorticity in momentum advection at open boundaries.</span>
<span id="L253">                                ! Options are:</span>
<span id="L254">                                !     none      - No adjustment.</span>
<span id="L255">                                !     zero      - Sets relative vorticity to zero.</span>
<span id="L256">                                !     freeslip  - Sets the normal gradient of tangential velocity to zero.</span>
<span id="L257">                                !     computed  - Computes the normal gradient of tangential velocity using</span>
<span id="L258">                                !                 external values of tangential velocity.</span>
<span id="L259">                                !     specified - Uses the external values of the normal gradient of</span>
<span id="L260">                                !                 tangential velocity.</span>
<span id="L261">OBC_STRAIN_CONFIG = &quot;freeslip&quot;  ! default = &quot;freeslip&quot;</span>
<span id="L262">                                ! Configuration for strain in horizontal viscosity at open boundaries.  Options</span>
<span id="L263">                                ! are:</span>
<span id="L264">                                !     none      - No adjustment.</span>
<span id="L265">                                !     zero      - Sets strain to zero.</span>
<span id="L266">                                !     freeslip  - Sets the normal gradient of tangential velocity to zero.</span>
<span id="L267">                                !     computed  - Computes the normal gradient of tangential velocity using</span>
<span id="L268">                                !                 external values of tangential velocity.</span>
<span id="L269">                                !     specified - Uses the external values of the normal gradient of</span>
<span id="L270">                                !                 tangential velocity.</span>
<span id="L271">OBC_ZERO_BIHARMONIC = True      !   [Boolean] default = False</span>
<span id="L272">                                ! If true, zeros the Laplacian of flow on open boundaries in the biharmonic</span>
<span id="L273">                                ! viscosity term.</span>
<span id="L274">MASK_OUTSIDE_OBCS = False       !   [Boolean] default = False</span>
<span id="L275">                                ! If true, set the areas outside open boundaries to be land.</span>
<span id="L276">RAMP_OBCS = False               !   [Boolean] default = False</span>
<span id="L277">                                ! If true, ramps from zero to the external values over time, with a ramping</span>
<span id="L278">                                ! timescale given by RAMP_TIMESCALE. Ramping SSH only so far.</span>
<span id="L279">OBC_RAMP_TIMESCALE = 1.0        !   [days] default = 1.0</span>
<span id="L280">                                ! If RAMP_OBCS is true, this sets the ramping timescale.</span>
<span id="L281">OBC_TIDE_N_CONSTITUENTS = 0     ! default = 0</span>
<span id="L282">                                ! Number of tidal constituents being added to the open boundary.</span>
<span id="L283">EXTERIOR_OBC_BUG = True         !   [Boolean] default = True</span>
<span id="L284">                                ! If true, recover a bug in barotropic solver and other routines when boundary</span>
<span id="L285">                                ! contitions interior to the domain are used.</span>
<span id="L286">OBC_HOR_INDEXING_BUG = True     !   [Boolean] default = True</span>
<span id="L287">                                ! If true, recover set of a horizontal indexing bugs in the OBC code.</span>
<span id="L288">OBC_TEMP_SALT_NEEDED_BUG = True !   [Boolean] default = True</span>
<span id="L289">                                ! If true, recover a bug that OBC temperature and salinity can be ignored even</span>
<span id="L290">                                ! if they are registered tracers in the rest of the model.</span>
<span id="L291">IGNORE_DT_OBC_SEG_UPDATE_OBGC = False !   [Boolean] default = False</span>
<span id="L292">                                ! If true, DT_OBC_SEG_UPDATE_OBGC is ignored and all OBC segment tracer data</span>
<span id="L293">                                ! (T/S and BGC) is updated every tracer advection step.  If false, T/S is</span>
<span id="L294">                                ! updated every dynamic step, which is unnecessary, while BGC follows its own</span>
<span id="L295">                                ! update schedule, which may not reproduce across restarts. Once</span>
<span id="L296">                                ! DT_OBC_SEG_UPDATE_OBGC is deprecated, only the &#x27;true&#x27; path will be needed.</span>
<span id="L297">OBC_TRACER_DZ_BUG = True        !   [Boolean] default = True</span>
<span id="L298">                                ! If true, recover a bug that OBC tracer segment data is read without</span>
<span id="L299">                                ! recomputing segment layer thicknesses from the current layer thicknesses and</span>
<span id="L300">                                ! thermodynamic state.</span>
<span id="L301">OBC_SEGMENT_001 = &quot;J=N,I=N:0,FLATHER,ORLANSKI&quot; !</span>
<span id="L302">                                ! Documentation needs to be dynamic?????</span>
<span id="L303">OBC_SEGMENT_002 = &quot;J=0,I=0:N,FLATHER,ORLANSKI&quot; !</span>
<span id="L304">                                ! Documentation needs to be dynamic?????</span>
<span id="L305">OBC_SEGMENT_003 = &quot;I=N,J=0:N,FLATHER,ORLANSKI&quot; !</span>
<span id="L306">                                ! Documentation needs to be dynamic?????</span>
<span id="L307">OBC_SEGMENT_004 = &quot;I=0,J=N:0,FLATHER,ORLANSKI&quot; !</span>
<span id="L308">                                ! Documentation needs to be dynamic?????</span>
<span id="L309">OBC_RADIATION_MAX = 10.0        !   [nondim] default = 1.0</span>
<span id="L310">                                ! The maximum magnitude of the baroclinic radiation velocity (or speed of</span>
<span id="L311">                                ! characteristics), in gridpoints per timestep.  This is only used if one of the</span>
<span id="L312">                                ! open boundary segments is using Orlanski.</span>
<span id="L313">OBC_RAD_VEL_WT = 0.3            !   [nondim] default = 0.3</span>
<span id="L314">                                ! The relative weighting for the baroclinic radiation velocities (or speed of</span>
<span id="L315">                                ! characteristics) at the new time level (1) or the running mean (0) for</span>
<span id="L316">                                ! velocities. Valid values range from 0 to 1. This is only used if one of the</span>
<span id="L317">                                ! open boundary segments is using Orlanski.</span>
<span id="L318">OBC_TRACER_RESERVOIR_LENGTH_SCALE_OUT = 0.0 !   [m] default = 0.0</span>
<span id="L319">                                ! An effective length scale for the tracer reservoir update when the flow is</span>
<span id="L320">                                ! exiting the domain. If positive, the reservoir relaxes toward the interior</span>
<span id="L321">                                ! concentration with this length scale. If zero (default), the length scale is</span>
<span id="L322">                                ! truly zero: the reservoir is set instantly to the interior concentration on</span>
<span id="L323">                                ! outflow. If negative, the length scale is effectively infinite: the reservoir</span>
<span id="L324">                                ! is never updated on outflow.</span>
<span id="L325">OBC_TRACER_RESERVOIR_LENGTH_SCALE_IN = 0.0 !   [m] default = 0.0</span>
<span id="L326">                                ! An effective length scale for the tracer reservoir update when the flow is</span>
<span id="L327">                                ! entering the domain. If positive, the reservoir relaxes toward the external</span>
<span id="L328">                                ! OBC concentration with this length scale. If zero (default), the length scale</span>
<span id="L329">                                ! is truly zero: the reservoir is set instantly to the external OBC</span>
<span id="L330">                                ! concentration on inflow. If negative, the length scale is effectively</span>
<span id="L331">                                ! infinite: the reservoir is never updated on inflow.</span>
<span id="L332">OBC_THICKNESS_RESERVOIR_LENGTH_SCALE_OUT = 0.0 !   [m] default = 0.0</span>
<span id="L333">                                ! An effective length scale for restoring the layer thickness at the boundaries</span>
<span id="L334">                                ! to externally imposed values when the flow is exiting the domain.</span>
<span id="L335">OBC_THICKNESS_RESERVOIR_LENGTH_SCALE_IN = 0.0 !   [m] default = 0.0</span>
<span id="L336">                                ! An effective length scale for restoring the layer thickness at the boundaries</span>
<span id="L337">                                ! to values from the interior when the flow is entering the domain.</span>
<span id="L338">OBC_REMAPPING_SCHEME = &quot;PLM&quot;    ! default = &quot;PLM&quot;</span>
<span id="L339">                                ! This sets the reconstruction scheme used for OBC vertical remapping for all</span>
<span id="L340">                                ! variables. It can be one of the following schemes:</span>
<span id="L341">                                ! PCM         (1st-order accurate)</span>
<span id="L342">                                ! PLM         (2nd-order accurate)</span>
<span id="L343">                                ! PLM_HYBGEN  (2nd-order accurate)</span>
<span id="L344">                                ! PPM_H4      (3rd-order accurate)</span>
<span id="L345">                                ! PPM_IH4     (3rd-order accurate)</span>
<span id="L346">                                ! PPM_HYBGEN  (3rd-order accurate)</span>
<span id="L347">                                ! WENO_HYBGEN (3rd-order accurate)</span>
<span id="L348">                                ! PQM_IH4IH3  (4th-order accurate)</span>
<span id="L349">                                ! PQM_IH6IH5  (5th-order accurate)</span>
<span id="L350">BRUSHCUTTER_MODE = False        !   [Boolean] default = False</span>
<span id="L351">                                ! If true, read external OBC data on the supergrid.</span>
<span id="L352">REMAPPING_ANSWER_DATE = 99991231 ! default = 99991231</span>
<span id="L353">                                ! The vintage of the expressions and order of arithmetic to use for remapping.</span>
<span id="L354">                                ! Values below 20190101 result in the use of older, less accurate expressions</span>
<span id="L355">                                ! that were in use at the end of 2018.  Higher values result in the use of more</span>
<span id="L356">                                ! robust and accurate forms of mathematically equivalent expressions.</span>
<span id="L357">OBC_REMAPPING_USE_OM4_SUBCELLS = True !   [Boolean] default = True</span>
<span id="L358">                                ! If true, use the OM4 remapping-via-subcells algorithm for neutral diffusion.</span>
<span id="L359">                                ! See REMAPPING_USE_OM4_SUBCELLS for more details. We recommend setting this</span>
<span id="L360">                                ! option to false.</span>
<span id="L361">OBC_PROJECTION_BUG = True       !   [Boolean] default = True</span>
<span id="L362">                                ! If false, use only interior ocean points at OBCs to specify several</span>
<span id="L363">                                ! calculations at OBC points, and it avoids applying a land mask at the bay-like</span>
<span id="L364">                                ! intersection of orthogonal OBC segments.  Otherwise the calculation of terms</span>
<span id="L365">                                ! like the potential vorticity used in the barotropic solver relies on</span>
<span id="L366">                                ! bathymetry or other fields being projected outward across OBCs.  This option</span>
<span id="L367">                                ! changes answers for some configurations that use OBCs.</span>
<span id="L368">MASKING_DEPTH = -9999.0         !   [m] default = -9999.0</span>
<span id="L369">                                ! The depth below which to mask points as land points, for which all fluxes are</span>
<span id="L370">                                ! zeroed out. MASKING_DEPTH is ignored if it has the special default value.</span>
<span id="L371"></span>
<span id="L372">! === module MOM_fixed_initialization ===</span>
<span id="L373">CHANNEL_CONFIG = &quot;none&quot;         ! default = &quot;none&quot;</span>
<span id="L374">                                ! A parameter that determines which set of channels are</span>
<span id="L375">                                ! restricted to specific  widths.  Options are:</span>
<span id="L376">                                !     none - All channels have the grid width.</span>
<span id="L377">                                !     global_1deg - Sets 16 specific channels appropriate</span>
<span id="L378">                                !       for a 1-degree model, as used in CM2G.</span>
<span id="L379">                                !     list - Read the channel locations and widths from a</span>
<span id="L380">                                !       text file, like MOM_channel_list in the MOM_SIS</span>
<span id="L381">                                !       test case.</span>
<span id="L382">                                !     file - Read open face widths everywhere from a</span>
<span id="L383">                                !       NetCDF file on the model grid.</span>
<span id="L384">SUBGRID_TOPO_AT_VEL = False     !   [Boolean] default = False</span>
<span id="L385">                                ! If true, use variables from TOPO_AT_VEL_FILE as parameters for porous barrier.</span>
<span id="L386">ROTATION = &quot;beta&quot;               ! default = &quot;2omegasinlat&quot;</span>
<span id="L387">                                ! This specifies how the Coriolis parameter is specified:</span>
<span id="L388">                                !     2omegasinlat - Use twice the planetary rotation rate</span>
<span id="L389">                                !       times the sine of latitude.</span>
<span id="L390">                                !     betaplane - Use a beta-plane or f-plane.</span>
<span id="L391">                                !     USER - call a user modified routine.</span>
<span id="L392">F_0 = 0.0                       !   [s-1] default = 0.0</span>
<span id="L393">                                ! The reference value of the Coriolis parameter with the betaplane option.</span>
<span id="L394">BETA = 0.0                      !   [m-1 s-1] default = 0.0</span>
<span id="L395">                                ! The northward gradient of the Coriolis parameter with the betaplane option.</span>
<span id="L396">BETA_LAT_REF = 0.0              !   [kilometers] default = 0.0</span>
<span id="L397">                                ! The reference latitude (origin) of the beta-plane</span>
<span id="L398">GRID_ROTATION_ANGLE_BUGS = False !   [Boolean] default = False</span>
<span id="L399">                                ! If true, use an older algorithm to calculate the sine and cosines needed</span>
<span id="L400">                                ! rotate between grid-oriented directions and true north and east.  Differences</span>
<span id="L401">                                ! arise at the tripolar fold.</span>
<span id="L402">DT_OBC_SEG_UPDATE_OBGC = 120.0  !   [s] default = 120.0</span>
<span id="L403">                                ! The time between OBC segment data updates for OBGC tracers.  This must be an</span>
<span id="L404">                                ! integer multiple of DT and DT_THERM.  The default is set to DT.</span>
<span id="L405">OBC_BGC_TIME_REF_BUG = True     !   [Boolean] default = True</span>
<span id="L406">                                ! If true, recover a bug that the BGC OBC segment update schedule is referenced</span>
<span id="L407">                                ! to the start of the current run rather than the overall start time, which can</span>
<span id="L408">                                ! lead to restart reproducibility failures.</span>
<span id="L409"></span>
<span id="L410">! === module MOM_verticalGrid ===</span>
<span id="L411">! Parameters providing information about the vertical grid.</span>
<span id="L412">G_EARTH = 9.8                   !   [m s-2] default = 9.8</span>
<span id="L413">                                ! The gravitational acceleration of the Earth.</span>
<span id="L414">RHO_0 = 1031.0                  !   [kg m-3] default = 1035.0</span>
<span id="L415">                                ! The mean ocean density used with BOUSSINESQ true to calculate accelerations</span>
<span id="L416">                                ! and the mass for conservation properties, or with BOUSSINESQ false to convert</span>
<span id="L417">                                ! some parameters from vertical units of m to kg m-2.</span>
<span id="L418">BOUSSINESQ = True               !   [Boolean] default = True</span>
<span id="L419">                                ! If true, make the Boussinesq approximation.</span>
<span id="L420">ANGSTROM = 1.0E-10              !   [m] default = 1.0E-10</span>
<span id="L421">                                ! The minimum layer thickness, usually one-Angstrom.</span>
<span id="L422">H_TO_M = 1.0                    !   [m H-1] default = 1.0</span>
<span id="L423">                                ! A constant that translates the model&#x27;s internal units of thickness into m.</span>
<span id="L424">NK = 10                         !   [nondim]</span>
<span id="L425">                                ! The number of model layers.</span>
<span id="L426"></span>
<span id="L427">! === module MOM_tracer_registry ===</span>
<span id="L428"></span>
<span id="L429">! === module MOM_restart ===</span>
<span id="L430">PARALLEL_RESTARTFILES = False   !   [Boolean] default = False</span>
<span id="L431">                                ! If true, the IO layout is used to group processors that write to the same</span>
<span id="L432">                                ! restart file or each processor writes its own (numbered) restart file. If</span>
<span id="L433">                                ! false, a single restart file is generated combining output from all PEs.</span>
<span id="L434">RESTARTFILE = &quot;MOM.res&quot;         ! default = &quot;MOM.res&quot;</span>
<span id="L435">                                ! The name-root of the restart file.</span>
<span id="L436">MAX_FIELDS = 100                ! default = 100</span>
<span id="L437">                                ! The maximum number of restart fields that can be used.</span>
<span id="L438">RESTART_CHECKSUMS_REQUIRED = True !   [Boolean] default = True</span>
<span id="L439">                                ! If true, require the restart checksums to match and error out otherwise. Users</span>
<span id="L440">                                ! may want to avoid this comparison if for example the restarts are made from a</span>
<span id="L441">                                ! run with a different mask_table than the current run, in which case the</span>
<span id="L442">                                ! checksums will not match and cause crash.</span>
<span id="L443">ENSEMBLE_APPENDIX_PREFIX = &quot;&quot;   ! default = &quot;&quot;</span>
<span id="L444">                                ! If set to a non-empty string, this value specifies the substring after which</span>
<span id="L445">                                ! the ensemble appendix is inserted in restart, initial conditions, and ocean</span>
<span id="L446">                                ! geometry file names. If the specified substring is not found in any of those</span>
<span id="L447">                                ! output file names, the model terminates with an error.</span>
<span id="L448">RESTART_SYMMETRIC_CHECKSUMS = False !   [Boolean] default = False</span>
<span id="L449">                                ! If true, do the restart checksums on all the edge points for a non-reentrant</span>
<span id="L450">                                ! grid.  This requires that SYMMETRIC_MEMORY_ is defined at compile time.</span>
<span id="L451">RESTART_STAGGERED_CHECKSUMS_BUG = True !   [Boolean] default = True</span>
<span id="L452">                                ! If true, recover a bug in which the restart checksums of fields at velocity or</span>
<span id="L453">                                ! corner points are calculated over a range that is shifted one point to the</span>
<span id="L454">                                ! west or south with symmetric memory.  Setting this to false changes the</span>
<span id="L455">                                ! checksums written into the restart files, so restarts written with it true</span>
<span id="L456">                                ! will fail their checksum test unless RESTART_CHECKSUMS_REQUIRED is also false.</span>
<span id="L457">RESTART_UNSIGNED_ZEROS = False  !   [Boolean] default = False</span>
<span id="L458">                                ! If true, convert any negative zeros that would be written to the restart file</span>
<span id="L459">                                ! into ordinary unsigned zeros.  This does not change answers, but it can be</span>
<span id="L460">                                ! helpful in comparing restart files after grid rotation, for example.</span>
<span id="L461">USE_FILTER = False              !   [Boolean] default = False</span>
<span id="L462">                                ! If true, use streaming band-pass filters to detect the instantaneous tidal</span>
<span id="L463">                                ! signals in the simulation.</span>
<span id="L464"></span>
<span id="L465">! === module MOM_tracer_flow_control ===</span>
<span id="L466">USE_USER_TRACER_EXAMPLE = False !   [Boolean] default = False</span>
<span id="L467">                                ! If true, use the USER_tracer_example tracer package.</span>
<span id="L468">USE_DOME_TRACER = True          !   [Boolean] default = False</span>
<span id="L469">                                ! If true, use the DOME_tracer tracer package.</span>
<span id="L470">USE_ISOMIP_TRACER = False       !   [Boolean] default = False</span>
<span id="L471">                                ! If true, use the ISOMIP_tracer tracer package.</span>
<span id="L472">USE_RGC_TRACER = False          !   [Boolean] default = False</span>
<span id="L473">                                ! If true, use the RGC_tracer tracer package.</span>
<span id="L474">USE_IDEAL_AGE_TRACER = False    !   [Boolean] default = False</span>
<span id="L475">                                ! If true, use the ideal_age_example tracer package.</span>
<span id="L476">USE_MARBL_TRACERS = False       !   [Boolean] default = False</span>
<span id="L477">                                ! If true, use the MARBL tracer package.</span>
<span id="L478">USE_REGIONAL_DYES = False       !   [Boolean] default = False</span>
<span id="L479">                                ! If true, use the regional_dyes tracer package.</span>
<span id="L480">USE_FILE_DYES = False           !   [Boolean] default = False</span>
<span id="L481">                                ! If true, use the file dyes tracer package.</span>
<span id="L482">USE_OIL_TRACER = False          !   [Boolean] default = False</span>
<span id="L483">                                ! If true, use the oil_tracer tracer package.</span>
<span id="L484">USE_ADVECTION_TEST_TRACER = False !   [Boolean] default = False</span>
<span id="L485">                                ! If true, use the advection_test_tracer tracer package.</span>
<span id="L486">USE_OCMIP2_CFC = False          !   [Boolean] default = False</span>
<span id="L487">                                ! If true, use the MOM_OCMIP2_CFC tracer package.</span>
<span id="L488">USE_CFC_CAP = False             !   [Boolean] default = False</span>
<span id="L489">                                ! If true, use the MOM_CFC_cap tracer package.</span>
<span id="L490">USE_generic_tracer = False      !   [Boolean] default = False</span>
<span id="L491">                                ! If true, use the MOM_generic_tracer packages.</span>
<span id="L492">USE_PSEUDO_SALT_TRACER = False  !   [Boolean] default = False</span>
<span id="L493">                                ! If true, use the pseudo salt tracer, typically run as a diagnostic.</span>
<span id="L494">USE_BOUNDARY_IMPULSE_TRACER = False !   [Boolean] default = False</span>
<span id="L495">                                ! If true, use the boundary impulse tracer.</span>
<span id="L496">USE_DYED_OBC_TRACER = False     !   [Boolean] default = False</span>
<span id="L497">                                ! If true, use the dyed_obc_tracer tracer package.</span>
<span id="L498">USE_NW2_TRACERS = False         !   [Boolean] default = False</span>
<span id="L499">                                ! If true, use the NeverWorld2 tracers.</span>
<span id="L500"></span>
<span id="L501">! === module DOME_tracer ===</span>
<span id="L502">DOME_TRACER_IC_FILE = &quot;&quot;        ! default = &quot;&quot;</span>
<span id="L503">                                ! The name of a file from which to read the initial conditions for the DOME</span>
<span id="L504">                                ! tracers, or blank to initialize them internally.</span>
<span id="L505">DOME_TRACER_STRIPE_WIDTH = 50.0 !   [km] default = 50.0</span>
<span id="L506">                                ! The meridional width of the vertical stripes in the initial condition for the</span>
<span id="L507">                                ! DOME tracers.</span>
<span id="L508">DOME_TRACER_STRIPE_LAT = 350.0  !   [km] default = 350.0</span>
<span id="L509">                                ! The southern latitude of the first vertical stripe in the initial condition</span>
<span id="L510">                                ! for the DOME tracers.</span>
<span id="L511">DOME_TRACER_SHEET_SPACING = 600.0 !   [m] default = 600.0</span>
<span id="L512">                                ! The vertical spacing between successive horizontal sheets of tracer in the</span>
<span id="L513">                                ! initial conditions for the DOME tracers, and twice the thickness of these</span>
<span id="L514">                                ! tracer sheets.</span>
<span id="L515">SPONGE = False                  !   [Boolean] default = False</span>
<span id="L516">                                ! If true, sponges may be applied anywhere in the domain. The exact location and</span>
<span id="L517">                                ! properties of those sponges are specified from MOM_initialization.F90.</span>
<span id="L518"></span>
<span id="L519">! === module MOM_boundary_update ===</span>
<span id="L520">OBC_VALUE_UPDATE_BUG = True     !   [Boolean] default = True</span>
<span id="L521">                                ! If true, recover a bug that OBC segment data does not update if all segments</span>
<span id="L522">                                ! use &#x27;value&#x27; and none uses &#x27;file&#x27;.</span>
<span id="L523">USE_FILE_OBC = False            !   [Boolean] default = False</span>
<span id="L524">                                ! If true, use external files for the open boundary.</span>
<span id="L525">USE_TIDAL_BAY_OBC = False       !   [Boolean] default = False</span>
<span id="L526">                                ! If true, use the tidal_bay open boundary.</span>
<span id="L527">USE_KELVIN_WAVE_OBC = False     !   [Boolean] default = False</span>
<span id="L528">                                ! If true, use the Kelvin wave open boundary.</span>
<span id="L529">USE_SHELFWAVE_OBC = False       !   [Boolean] default = False</span>
<span id="L530">                                ! If true, use the shelfwave open boundary.</span>
<span id="L531">USE_DYED_CHANNEL_OBC = False    !   [Boolean] default = False</span>
<span id="L532">                                ! If true, use the dyed channel open boundary.</span>
<span id="L533">OBC_SEGMENT_001_DATA = &quot;U=value:0.0,V=value:0.0,SSH=value:0.0&quot; !</span>
<span id="L534">                                ! OBC segment docs</span>
<span id="L535">OBC_SEGMENT_002_DATA = &quot;U=value:0.0,V=value:0.0,SSH=value:0.0&quot; !</span>
<span id="L536">                                ! OBC segment docs</span>
<span id="L537">OBC_SEGMENT_003_DATA = &quot;U=value:0.0,V=value:0.0,SSH=value:0.0&quot; !</span>
<span id="L538">                                ! OBC segment docs</span>
<span id="L539">OBC_SEGMENT_004_DATA = &quot;U=value:0.0,V=value:0.0,SSH=value:0.0&quot; !</span>
<span id="L540">                                ! OBC segment docs</span>
<span id="L541"></span>
<span id="L542">! === module MOM_coord_initialization ===</span>
<span id="L543">COORD_CONFIG = &quot;layer_ref&quot;      ! default = &quot;none&quot;</span>
<span id="L544">                                ! This specifies how layers are to be defined:</span>
<span id="L545">                                !     ALE or none - used to avoid defining layers in ALE mode</span>
<span id="L546">                                !     file - read coordinate information from the file</span>
<span id="L547">                                !       specified by (COORD_FILE).</span>
<span id="L548">                                !     BFB - Custom coords for buoyancy-forced basin case</span>
<span id="L549">                                !       based on SST_S, T_BOT and DRHO_DT.</span>
<span id="L550">                                !     linear - linear based on interfaces not layers</span>
<span id="L551">                                !     layer_ref - linear based on layer densities</span>
<span id="L552">                                !     ts_ref - use reference temperature and salinity</span>
<span id="L553">                                !     ts_range - use range of temperature and salinity</span>
<span id="L554">                                !       (T_REF and S_REF) to determine surface density</span>
<span id="L555">                                !       and GINT calculate internal densities.</span>
<span id="L556">                                !     gprime - use reference density (RHO_0) for surface</span>
<span id="L557">                                !       density and GINT calculate internal densities.</span>
<span id="L558">                                !     ts_profile - use temperature and salinity profiles</span>
<span id="L559">                                !       (read from COORD_FILE) to set layer densities.</span>
<span id="L560">                                !     USER - call a user modified routine.</span>
<span id="L561">GFS = 9.8                       !   [m s-2] default = 9.8</span>
<span id="L562">                                ! The reduced gravity at the free surface.</span>
<span id="L563">LIGHTEST_DENSITY = 1030.0       !   [kg m-3] default = 1031.0</span>
<span id="L564">                                ! The reference potential density used for layer 1.</span>
<span id="L565">DENSITY_RANGE = 2.0             !   [kg m-3] default = 2.0</span>
<span id="L566">                                ! The range of reference potential densities in the layers.</span>
<span id="L567"></span>
<span id="L568">! === module MOM_state_initialization ===</span>
<span id="L569">INPUTDIR = &quot;INPUT&quot;              ! default = &quot;.&quot;</span>
<span id="L570">                                ! The directory in which input files are found.</span>
<span id="L571">FATAL_INCONSISTENT_RESTART_TIME = False !   [Boolean] default = False</span>
<span id="L572">                                ! If true and a time_in value is provided to MOM_initialize_state, verify that</span>
<span id="L573">                                ! the time read from a restart file is the same as time_in, and issue a fatal</span>
<span id="L574">                                ! error if it is not.  Otherwise, simply set the time to time_in if present.</span>
<span id="L575">INIT_LAYERS_FROM_Z_FILE = False !   [Boolean] default = False</span>
<span id="L576">                                ! If true, initialize the layer thicknesses, temperatures, and salinities from a</span>
<span id="L577">                                ! Z-space file on a latitude-longitude grid.</span>
<span id="L578">THICKNESS_CONFIG = &quot;circle_obcs&quot; ! default = &quot;uniform&quot;</span>
<span id="L579">                                ! A string that determines how the initial layer thicknesses are specified for a</span>
<span id="L580">                                ! new run:</span>
<span id="L581">                                !     file - read interface heights from the file specified</span>
<span id="L582">                                !       by (THICKNESS_FILE).</span>
<span id="L583">                                !     thickness_file - read thicknesses from the file specified</span>
<span id="L584">                                !       by (THICKNESS_FILE).</span>
<span id="L585">                                !     mass_file - read thicknesses in units of mass per unit area from the file</span>
<span id="L586">                                !       specified by (THICKNESS_FILE).</span>
<span id="L587">                                !     coord - determined by ALE coordinate.</span>
<span id="L588">                                !     uniform - uniform thickness layers evenly distributed</span>
<span id="L589">                                !       between the surface and MAXIMUM_DEPTH.</span>
<span id="L590">                                !     list - read a list of positive interface depths.</span>
<span id="L591">                                !     param - use thicknesses from parameter THICKNESS_INIT_VALUES.</span>
<span id="L592">                                !     DOME - use a slope and channel configuration for the</span>
<span id="L593">                                !       DOME sill-overflow test case.</span>
<span id="L594">                                !     ISOMIP - use a configuration for the</span>
<span id="L595">                                !       ISOMIP test case.</span>
<span id="L596">                                !     benchmark - use the benchmark test case thicknesses.</span>
<span id="L597">                                !     Neverworld - use the Neverworld test case thicknesses.</span>
<span id="L598">                                !     search - search a density profile for the interface</span>
<span id="L599">                                !       densities. This is not yet implemented.</span>
<span id="L600">                                !     circle_obcs - the circle_obcs test case is used.</span>
<span id="L601">                                !     DOME2D - 2D version of DOME initialization.</span>
<span id="L602">                                !     adjustment2d - 2D lock exchange thickness ICs.</span>
<span id="L603">                                !     sloshing - sloshing gravity thickness ICs.</span>
<span id="L604">                                !     seamount - no motion test with seamount ICs.</span>
<span id="L605">                                !     dumbbell - sloshing channel ICs.</span>
<span id="L606">                                !     soliton - Equatorial Rossby soliton.</span>
<span id="L607">                                !     rossby_front - a mixed layer front in thermal wind balance.</span>
<span id="L608">                                !     USER - call a user modified routine.</span>
<span id="L609"></span>
<span id="L610">! === module circle_obcs_initialization ===</span>
<span id="L611">DISK_RADIUS = 24.0              !   [km]</span>
<span id="L612">                                ! The radius of the initially elevated disk in the circle_obcs test case.</span>
<span id="L613">DISK_X_OFFSET = 0.0             !   [km] default = 0.0</span>
<span id="L614">                                ! The x-offset of the initially elevated disk in the circle_obcs test case.</span>
<span id="L615">DISK_IC_AMPLITUDE = 5.0         !   [m] default = 5.0</span>
<span id="L616">                                ! Initial amplitude of interface height displacements in the circle_obcs test</span>
<span id="L617">                                ! case.</span>
<span id="L618">DEPRESS_INITIAL_SURFACE = False !   [Boolean] default = False</span>
<span id="L619">                                ! If true,  depress the initial surface to avoid huge tsunamis when a large</span>
<span id="L620">                                ! surface pressure is applied.</span>
<span id="L621">TRIM_IC_FOR_P_SURF = False      !   [Boolean] default = False</span>
<span id="L622">                                ! If true, cuts way the top of the column for initial conditions at the depth</span>
<span id="L623">                                ! where the hydrostatic pressure matches the imposed surface pressure which is</span>
<span id="L624">                                ! read from file.</span>
<span id="L625">VELOCITY_CONFIG = &quot;zero&quot;        ! default = &quot;zero&quot;</span>
<span id="L626">                                ! A string that determines how the initial velocities are specified for a new</span>
<span id="L627">                                ! run:</span>
<span id="L628">                                !     file - read velocities from the file specified</span>
<span id="L629">                                !       by (VELOCITY_FILE).</span>
<span id="L630">                                !     zero - the fluid is initially at rest.</span>
<span id="L631">                                !     uniform - the flow is uniform (determined by</span>
<span id="L632">                                !       parameters INITIAL_U_CONST and INITIAL_V_CONST).</span>
<span id="L633">                                !     rossby_front - a mixed layer front in thermal wind balance.</span>
<span id="L634">                                !     soliton - Equatorial Rossby soliton.</span>
<span id="L635">                                !     USER - call a user modified routine.</span>
<span id="L636">ODA_INCUPD = False              !   [Boolean] default = False</span>
<span id="L637">                                ! If true, oda incremental updates will be applied everywhere in the domain.</span>
<span id="L638">OBC_TS_RESERVOIR_INIT_BUG = True !   [Boolean] default = True</span>
<span id="L639">                                ! If true, set the OBC temperature and salinity reservoirs at the startup of a</span>
<span id="L640">                                ! new run from initial values that are set before remapping.</span>
<span id="L641">OBC_RESERVOIR_INIT_BUG = True   !   [Boolean] default = True</span>
<span id="L642">                                ! If true, set the OBC tracer reservoirs at the startup of a new run from the</span>
<span id="L643">                                ! interior tracer concentrations regardless of properties that may be explicitly</span>
<span id="L644">                                ! specified for the reservoir concentrations.</span>
<span id="L645">OBC_USER_CONFIG = &quot;none&quot;        ! default = &quot;none&quot;</span>
<span id="L646">                                ! A string that sets how the user code is invoked to set open boundary data:</span>
<span id="L647">                                !    DOME - specified inflow on northern boundary</span>
<span id="L648">                                !    dyed_channel - supercritical with dye on the inflow boundary</span>
<span id="L649">                                !    dyed_obcs - circle_obcs with dyes on the open boundaries</span>
<span id="L650">                                !    Kelvin - barotropic Kelvin wave forcing on the western boundary</span>
<span id="L651">                                !    shelfwave - Flather with shelf wave forcing on western boundary</span>
<span id="L652">                                !    supercritical - now only needed here for the allocations</span>
<span id="L653">                                !    tidal_bay - Flather with tidal forcing on eastern boundary</span>
<span id="L654">                                !    USER - user specified</span>
<span id="L655"></span>
<span id="L656">! === module MOM_diag_mediator ===</span>
<span id="L657">NUM_DIAG_COORDS = 1             ! default = 1</span>
<span id="L658">                                ! The number of diagnostic vertical coordinates to use. For each coordinate, an</span>
<span id="L659">                                ! entry in DIAG_COORDS must be provided.</span>
<span id="L660">DIAG_REMAPPING_USE_OM4_SUBCELLS = True !   [Boolean] default = True</span>
<span id="L661">                                ! If true, use the OM4 remapping-via-subcells algorithm for diagnostics. See</span>
<span id="L662">                                ! REMAPPING_USE_OM4_SUBCELLS for details. We recommend setting this option to</span>
<span id="L663">                                ! false.</span>
<span id="L664">USE_INDEX_DIAGNOSTIC_AXES = False !   [Boolean] default = False</span>
<span id="L665">                                ! If true, use a grid index coordinate convention for diagnostic axes.</span>
<span id="L666">SYMMETRIC_DOWNSAMPLE_SUMS = False !   [Boolean] default = False</span>
<span id="L667">                                ! If true, use rotationally symmetric sums when downsampling diagnostics.</span>
<span id="L668">DIAG_COORDS = &quot;z Z ZSTAR&quot;       ! default = &quot;z Z ZSTAR&quot;</span>
<span id="L669">                                ! A list of string tuples associating diag_table modules to a coordinate</span>
<span id="L670">                                ! definition used for diagnostics. Each string is of the form &quot;MODULE_SUFFIX</span>
<span id="L671">                                ! PARAMETER_SUFFIX COORDINATE_NAME&quot;.</span>
<span id="L672">DIAG_MISVAL = 1.0E+20           !   [various] default = 1.0E+20</span>
<span id="L673">                                ! Set the default missing value to use for diagnostics.</span>
<span id="L674">DIAG_AS_CHKSUM = False          !   [Boolean] default = False</span>
<span id="L675">                                ! Instead of writing diagnostics to the diag manager, write a text file</span>
<span id="L676">                                ! containing the checksum (bitcount) of the array.</span>
<span id="L677">NUM_DIAG_DOWNSAMP_LEV = 0       ! default = 0</span>
<span id="L678">                                ! The number of diagnostic downsample levels to use. For each level, an entry in</span>
<span id="L679">                                ! DIAG_DOWNSAMP_LEV must be provided.</span>
<span id="L680">AVAILABLE_DIAGS_FILE = &quot;available_diags.000000&quot; ! default = &quot;available_diags.000000&quot;</span>
<span id="L681">                                ! A file into which to write a list of all available ocean diagnostics that can</span>
<span id="L682">                                ! be included in a diag_table.</span>
<span id="L683">DIAG_COORD_DEF_Z = &quot;UNIFORM&quot;    ! default = &quot;UNIFORM&quot;</span>
<span id="L684">                                ! Determines how to specify the coordinate resolution. Valid options are:</span>
<span id="L685">                                !  PARAM       - use the vector-parameter DIAG_COORD_RES_Z</span>
<span id="L686">                                !  UNIFORM[:N] - uniformly distributed</span>
<span id="L687">                                !  FILE:string - read from a file. The string specifies</span>
<span id="L688">                                !                the filename and variable name, separated</span>
<span id="L689">                                !                by a comma or space, e.g. FILE:lev.nc,dz</span>
<span id="L690">                                !                or FILE:lev.nc,interfaces=zw</span>
<span id="L691">                                !  WOA09[:N]   - the WOA09 vertical grid (approximately)</span>
<span id="L692">                                !  WOA09INT[:N] - layers spanned by the WOA09 depths</span>
<span id="L693">                                !  WOA23INT[:N] - layers spanned by the WOA23 depths</span>
<span id="L694">                                !  FNC1:string - FNC1:dz_min,H_total,power,precision</span>
<span id="L695">                                !  HYBRID:string - read from a file. The string specifies</span>
<span id="L696">                                !                the filename and two variable names, separated</span>
<span id="L697">                                !                by a comma or space, for sigma-2 and dz.</span>
<span id="L698">                                !                e.g. HYBRID:vgrid.nc,sigma2,dz</span>
<span id="L699">                                !  HYBRID_3D:string - read from a file. The string specifies</span>
<span id="L700">                                !                the filename and two 3D variable names, separated</span>
<span id="L701">                                !                by a comma or space, for sigma-2 and dz. The</span>
<span id="L702">                                !                latter can be FNC1:string which is used everywhere.</span>
<span id="L703">                                !                e.g. HYBRID_3D:vgrid.nc,sigma2,dz</span>
<span id="L704">                                !  HYBRID_MAP:string - read from a file. The string specifies</span>
<span id="L705">                                !                the filename and three variable names, separated</span>
<span id="L706">                                !                by a comma or space, for map, sigma-2 and dz.</span>
<span id="L707">                                !                Map is a spatial index array with, maxval(map)=N,</span>
<span id="L708">                                !                and the others are 2D arrays containing N profiles.</span>
<span id="L709">                                !                Map typically contains integer values, but it can</span>
<span id="L710">                                !                contain real values, I+w, which imply using</span>
<span id="L711">                                !                the weighted sum of profiles I and I+1.</span>
<span id="L712">                                !                Dz can be FNC1:string which is used everywhere.</span>
<span id="L713">                                !                e.g. HYBRID_MAP:vgrid.nc,map,sigma2,dz</span>
<span id="L714"></span>
<span id="L715">! === module MOM_MEKE ===</span>
<span id="L716">USE_MEKE = False                !   [Boolean] default = False</span>
<span id="L717">                                ! If true, turns on the MEKE scheme which calculates a sub-grid mesoscale eddy</span>
<span id="L718">                                ! kinetic energy budget.</span>
<span id="L719"></span>
<span id="L720">! === module MOM_lateral_mixing_coeffs ===</span>
<span id="L721">USE_VARIABLE_MIXING = False     !   [Boolean] default = False</span>
<span id="L722">                                ! If true, the variable mixing code will be called.  This allows diagnostics to</span>
<span id="L723">                                ! be created even if the scheme is not used.  If KHTR_SLOPE_CFF&gt;0 or</span>
<span id="L724">                                ! KhTh_Slope_Cff&gt;0, this is set to true regardless of what is in the parameter</span>
<span id="L725">                                ! file.</span>
<span id="L726">USE_VISBECK = False             !   [Boolean] default = False</span>
<span id="L727">                                ! If true, use the Visbeck et al. (1997) formulation for</span>
<span id="L728">                                ! thickness diffusivity.</span>
<span id="L729">RESOLN_SCALED_KH = False        !   [Boolean] default = False</span>
<span id="L730">                                ! If true, the Laplacian lateral viscosity is scaled away when the first</span>
<span id="L731">                                ! baroclinic deformation radius is well resolved.</span>
<span id="L732">DEPTH_SCALED_KHTH = False       !   [Boolean] default = False</span>
<span id="L733">                                ! If true, KHTH is scaled away when the depth is shallower than a reference</span>
<span id="L734">                                ! depth: KHTH = MIN(1,H/H0)**N * KHTH, where H0 is a reference depth, controlled</span>
<span id="L735">                                ! via DEPTH_SCALED_KHTH_H0, and the exponent (N) is controlled via</span>
<span id="L736">                                ! DEPTH_SCALED_KHTH_EXP.</span>
<span id="L737">RESOLN_SCALED_KHTH = False      !   [Boolean] default = False</span>
<span id="L738">                                ! If true, the interface depth diffusivity is scaled away when the first</span>
<span id="L739">                                ! baroclinic deformation radius is well resolved.</span>
<span id="L740">RESOLN_SCALED_KHTR = False      !   [Boolean] default = False</span>
<span id="L741">                                ! If true, the epipycnal tracer diffusivity is scaled away when the first</span>
<span id="L742">                                ! baroclinic deformation radius is well resolved.</span>
<span id="L743">RESOLN_USE_EBT = False          !   [Boolean] default = False</span>
<span id="L744">                                ! If true, uses the equivalent barotropic wave speed instead of first baroclinic</span>
<span id="L745">                                ! wave for calculating the resolution function.</span>
<span id="L746">BACKSCAT_EBT_POWER = 0.0        !   [nondim] default = 0.0</span>
<span id="L747">                                ! Power to raise EBT vertical structure to when backscatter has vertical</span>
<span id="L748">                                ! structure.</span>
<span id="L749">BS_USE_SQG_STRUCT = False       !   [Boolean] default = False</span>
<span id="L750">                                ! If true, the SQG vertical structure is used for backscatter on the condition</span>
<span id="L751">                                ! that BS_EBT_power=0</span>
<span id="L752">KHTH_USE_EBT_STRUCT = False     !   [Boolean] default = False</span>
<span id="L753">                                ! If true, uses the equivalent barotropic structure as the vertical structure of</span>
<span id="L754">                                ! thickness diffusivity.</span>
<span id="L755">KHTH_USE_SQG_STRUCT = False     !   [Boolean] default = False</span>
<span id="L756">                                ! If true, uses the surface quasigeostrophic structure as the vertical structure</span>
<span id="L757">                                ! of thickness diffusivity.</span>
<span id="L758">KHTR_USE_EBT_STRUCT = False     !   [Boolean] default = False</span>
<span id="L759">                                ! If true, uses the equivalent barotropic structure as the vertical structure of</span>
<span id="L760">                                ! tracer diffusivity.</span>
<span id="L761">KHTR_USE_SQG_STRUCT = False     !   [Boolean] default = False</span>
<span id="L762">                                ! If true, uses the surface quasigeostrophic structure as the vertical structure</span>
<span id="L763">                                ! of tracer diffusivity.</span>
<span id="L764">KD_GL90_USE_EBT_STRUCT = False  !   [Boolean] default = False</span>
<span id="L765">                                ! If true, uses the equivalent barotropic structure as the vertical structure of</span>
<span id="L766">                                ! diffusivity in the GL90 scheme.</span>
<span id="L767">KD_GL90_USE_SQG_STRUCT = False  !   [Boolean] default = False</span>
<span id="L768">                                ! If true, uses the equivalent barotropic structure as the vertical structure of</span>
<span id="L769">                                ! diffusivity in the GL90 scheme.</span>
<span id="L770">KHTH_SLOPE_CFF = 0.0            !   [nondim] default = 0.0</span>
<span id="L771">                                ! The nondimensional coefficient in the Visbeck formula for the interface depth</span>
<span id="L772">                                ! diffusivity</span>
<span id="L773">KHTR_SLOPE_CFF = 0.0            !   [nondim] default = 0.0</span>
<span id="L774">                                ! The nondimensional coefficient in the Visbeck formula for the epipycnal tracer</span>
<span id="L775">                                ! diffusivity</span>
<span id="L776">USE_STORED_SLOPES = False       !   [Boolean] default = False</span>
<span id="L777">                                ! If true, the isopycnal slopes are calculated once and stored for re-use. This</span>
<span id="L778">                                ! uses more memory but avoids calling the equation of state more times than</span>
<span id="L779">                                ! should be necessary.</span>
<span id="L780">VERY_SMALL_FREQUENCY = 1.0E-17  !   [s-1] default = 1.0E-17</span>
<span id="L781">                                ! A miniscule frequency that is used to avoid division by 0.  The default value</span>
<span id="L782">                                ! is roughly (pi / (the age of the universe)).</span>
<span id="L783">USE_STANLEY_ISO = False         !   [Boolean] default = False</span>
<span id="L784">                                ! If true, turn on Stanley SGS T variance parameterization in isopycnal slope</span>
<span id="L785">                                ! code.</span>
<span id="L786">MIXING_COEFS_OBC_BUG = True     !   [Boolean] default = True</span>
<span id="L787">                                ! If false, use only interior data for thickness weighting in lateral mixing</span>
<span id="L788">                                ! coefficient calculations and to calculate stratification and other fields at</span>
<span id="L789">                                ! open boundary condition faces.</span>
<span id="L790">RESOLN_FUNCTION_OBC_BUG = True  !   [Boolean] default = True</span>
<span id="L791">                                ! If false, use only interior data for calculating the resolution functions at</span>
<span id="L792">                                ! open boundary condition faces and vertices.</span>
<span id="L793">KD_SMOOTH = 1.0E-06             !   [m2 s-1] default = 1.0E-06</span>
<span id="L794">                                ! A diapycnal diffusivity that is used to interpolate more sensible values of T</span>
<span id="L795">                                ! &amp; S into thin layers.</span>
<span id="L796">USE_QG_LEITH_GM = False         !   [Boolean] default = False</span>
<span id="L797">                                ! If true, use the QG Leith viscosity as the GM coefficient.</span>
<span id="L798"></span>
<span id="L799">! === module MOM_set_visc ===</span>
<span id="L800">SET_VISC_ANSWER_DATE = 20260703 ! default = 20260703</span>
<span id="L801">                                ! The vintage of the order of arithmetic and expressions in the set viscosity</span>
<span id="L802">                                ! calculations.  Values below 20190101 recover the answers from the end of 2018,</span>
<span id="L803">                                ! while higher values use updated and more robust forms of the same expressions.</span>
<span id="L804">                                ! Values below 20260704 use the non-reproducible power operator in place of</span>
<span id="L805">                                ! cuberoot() when finding the open distances with CHANNEL_DRAG.</span>
<span id="L806">BOTTOMDRAGLAW = True            !   [Boolean] default = True</span>
<span id="L807">                                ! If true, the bottom stress is calculated with a drag law of the form</span>
<span id="L808">                                ! c_drag*|u|*u. The velocity magnitude may be an assumed value or it may be</span>
<span id="L809">                                ! based on the actual velocity in the bottommost HBBL, depending on LINEAR_DRAG.</span>
<span id="L810">DRAG_AS_BODY_FORCE = False      !   [Boolean] default = False</span>
<span id="L811">                                ! If true, the bottom stress is imposed as an explicit body force applied over a</span>
<span id="L812">                                ! fixed distance from the bottom, rather than as an implicit calculation based</span>
<span id="L813">                                ! on an enhanced near-bottom viscosity. The thickness of the bottom boundary</span>
<span id="L814">                                ! layer is HBBL.</span>
<span id="L815">CHANNEL_DRAG = False            !   [Boolean] default = False</span>
<span id="L816">                                ! If true, the bottom drag is exerted directly on each layer proportional to the</span>
<span id="L817">                                ! fraction of the bottom it overlies.</span>
<span id="L818">LINEAR_DRAG = False             !   [Boolean] default = False</span>
<span id="L819">                                ! If LINEAR_DRAG and BOTTOMDRAGLAW are defined the drag law is</span>
<span id="L820">                                ! cdrag*DRAG_BG_VEL*u.</span>
<span id="L821">DYNAMIC_VISCOUS_ML = False      !   [Boolean] default = False</span>
<span id="L822">                                ! If true, use a bulk Richardson number criterion to determine the mixed layer</span>
<span id="L823">                                ! thickness for viscosity.</span>
<span id="L824">OMEGA = 7.2921E-05              !   [s-1] default = 7.2921E-05</span>
<span id="L825">                                ! The rotation rate of the earth.</span>
<span id="L826">HBBL = 10.0                     !   [m]</span>
<span id="L827">                                ! The thickness of a bottom boundary layer with a viscosity increased by</span>
<span id="L828">                                ! KV_EXTRA_BBL if BOTTOMDRAGLAW is not defined, or the thickness over which</span>
<span id="L829">                                ! near-bottom velocities are averaged for the drag law if BOTTOMDRAGLAW is</span>
<span id="L830">                                ! defined but LINEAR_DRAG is not.</span>
<span id="L831">CDRAG = 0.002                   !   [nondim] default = 0.003</span>
<span id="L832">                                ! CDRAG is the drag coefficient relating the magnitude of the velocity field to</span>
<span id="L833">                                ! the bottom stress. CDRAG is only used if BOTTOMDRAGLAW is defined.</span>
<span id="L834">CDRAG_MAP = False               !   [Boolean] default = False</span>
<span id="L835">                                ! If true, apply a spatially varying scaling factor to CDRAG, specified by</span>
<span id="L836">                                ! CDRAG_VAR in CDRAG_FILE.</span>
<span id="L837">BBL_USE_TIDAL_BG = False        !   [Boolean] default = False</span>
<span id="L838">                                ! Flag to use the tidal RMS amplitude in place of constant background velocity</span>
<span id="L839">                                ! for computing u* in the BBL. This flag is only used when BOTTOMDRAGLAW is true</span>
<span id="L840">                                ! and LINEAR_DRAG is false.</span>
<span id="L841">DRAG_BG_VEL = 0.05              !   [m s-1] default = 0.0</span>
<span id="L842">                                ! DRAG_BG_VEL is either the assumed bottom velocity (with LINEAR_DRAG) or an</span>
<span id="L843">                                ! unresolved  velocity that is combined with the resolved velocity to estimate</span>
<span id="L844">                                ! the velocity magnitude.  DRAG_BG_VEL is only used when BOTTOMDRAGLAW is</span>
<span id="L845">                                ! defined.</span>
<span id="L846">BBL_THICK_MIN = 0.1             !   [m] default = 0.0</span>
<span id="L847">                                ! The minimum bottom boundary layer thickness that can be used with</span>
<span id="L848">                                ! BOTTOMDRAGLAW. This might be Kv/(cdrag*drag_bg_vel) to give Kv as the minimum</span>
<span id="L849">                                ! near-bottom viscosity.</span>
<span id="L850">HTBL_SHELF_MIN = 0.1            !   [m] default = 0.1</span>
<span id="L851">                                ! The minimum top boundary layer thickness that can be used with BOTTOMDRAGLAW.</span>
<span id="L852">                                ! This might be Kv/(cdrag*drag_bg_vel) to give Kv as the minimum near-top</span>
<span id="L853">                                ! viscosity.</span>
<span id="L854">HTBL_SHELF = 10.0               !   [m] default = 10.0</span>
<span id="L855">                                ! The thickness over which near-surface velocities are averaged for the drag law</span>
<span id="L856">                                ! under an ice shelf.  By default this is the same as HBBL</span>
<span id="L857">KV = 1.0E-04                    !   [m2 s-1]</span>
<span id="L858">                                ! The background kinematic viscosity in the interior. The molecular value, ~1e-6</span>
<span id="L859">                                ! m2 s-1, may be used.</span>
<span id="L860">KV_BBL_MIN = 1.0E-04            !   [m2 s-1] default = 1.0E-04</span>
<span id="L861">                                ! The minimum viscosities in the bottom boundary layer.</span>
<span id="L862">KV_TBL_MIN = 1.0E-04            !   [m2 s-1] default = 1.0E-04</span>
<span id="L863">                                ! The minimum viscosities in the top boundary layer.</span>
<span id="L864">CORRECT_BBL_BOUNDS = False      !   [Boolean] default = False</span>
<span id="L865">                                ! If true, uses the correct bounds on the BBL thickness and viscosity so that</span>
<span id="L866">                                ! the bottom layer feels the intended drag.</span>
<span id="L867"></span>
<span id="L868">! === module MOM_thickness_diffuse ===</span>
<span id="L869">USE_THICKNESS_DIFFUSE_ANN = False !   [Boolean] default = False</span>
<span id="L870">                                ! If true, use the ANN to compute the mesoscale streamfunction for thickness</span>
<span id="L871">                                ! diffusivity.</span>
<span id="L872">KHTH = 0.0                      !   [m2 s-1] default = 0.0</span>
<span id="L873">                                ! The background horizontal thickness diffusivity.</span>
<span id="L874">READ_KHTH = False               !   [Boolean] default = False</span>
<span id="L875">                                ! If true, read a file (given by KHTH_FILE) containing the spatially varying</span>
<span id="L876">                                ! horizontal isopycnal height diffusivity.</span>
<span id="L877">KHTH_MIN = 0.0                  !   [m2 s-1] default = 0.0</span>
<span id="L878">                                ! The minimum horizontal thickness diffusivity.</span>
<span id="L879">KHTH_MAX = 0.0                  !   [m2 s-1] default = 0.0</span>
<span id="L880">                                ! The maximum horizontal thickness diffusivity.</span>
<span id="L881">KHTH_MAX_CFL = 0.8              !   [nondimensional] default = 0.8</span>
<span id="L882">                                ! The maximum value of the local diffusive CFL ratio that is permitted for the</span>
<span id="L883">                                ! thickness diffusivity. 1.0 is the marginally unstable value in a pure layered</span>
<span id="L884">                                ! model, but much smaller numbers (e.g. 0.1) seem to work better for ALE-based</span>
<span id="L885">                                ! models.</span>
<span id="L886">KH_ETA_CONST = 0.0              !   [m2 s-1] default = 0.0</span>
<span id="L887">                                ! The background horizontal diffusivity of the interface heights (without</span>
<span id="L888">                                ! considering the layer density structure).  If diffusive CFL limits are</span>
<span id="L889">                                ! encountered, the diffusivities of the isopycnals and the interfaces heights</span>
<span id="L890">                                ! are scaled back proportionately.</span>
<span id="L891">KH_ETA_VEL_SCALE = 0.0          !   [m s-1] default = 0.0</span>
<span id="L892">                                ! A velocity scale that is multiplied by the grid spacing to give a contribution</span>
<span id="L893">                                ! to the horizontal diffusivity of the interface heights (without considering</span>
<span id="L894">                                ! the layer density structure).</span>
<span id="L895">DETANGLE_INTERFACES = False     !   [Boolean] default = False</span>
<span id="L896">                                ! If defined add 3-d structured enhanced interface height diffusivities to</span>
<span id="L897">                                ! horizontally smooth jagged layers.</span>
<span id="L898">KHTH_SLOPE_MAX = 0.01           !   [nondim] default = 0.01</span>
<span id="L899">                                ! A slope beyond which the calculated isopycnal slope is not reliable and is</span>
<span id="L900">                                ! scaled away.</span>
<span id="L901">KHTH_USE_FGNV_STREAMFUNCTION = False !   [Boolean] default = False</span>
<span id="L902">                                ! If true, use the streamfunction formulation of Ferrari et al., 2010, which</span>
<span id="L903">                                ! effectively emphasizes graver vertical modes by smoothing in the vertical.</span>
<span id="L904">USE_STANLEY_GM = False          !   [Boolean] default = False</span>
<span id="L905">                                ! If true, turn on Stanley SGS T variance parameterization in GM code.</span>
<span id="L906">MEKE_GM_SRC_ALT = False         !   [Boolean] default = False</span>
<span id="L907">                                ! If true, use the GM energy conversion form S^2*N^2*kappa rather than the</span>
<span id="L908">                                ! streamfunction for the GM source term.</span>
<span id="L909">MEKE_GEOMETRIC = False          !   [Boolean] default = False</span>
<span id="L910">                                ! If true, uses the GM coefficient formulation from the GEOMETRIC framework</span>
<span id="L911">                                ! (Marshall et al., 2012).</span>
<span id="L912">USE_GME = False                 !   [Boolean] default = False</span>
<span id="L913">                                ! If true, use the GM+E backscatter scheme in association with the Gent and</span>
<span id="L914">                                ! McWilliams parameterization.</span>
<span id="L915">USE_GM_WORK_BUG = False         !   [Boolean] default = False</span>
<span id="L916">                                ! If true, compute the top-layer work tendency on the u-grid with the incorrect</span>
<span id="L917">                                ! sign, for legacy reproducibility.</span>
<span id="L918"></span>
<span id="L919">! === module MOM_dynamics_split_RK2 ===</span>
<span id="L920">TIDES = False                   !   [Boolean] default = False</span>
<span id="L921">                                ! If true, apply tidal momentum forcing.</span>
<span id="L922">CALCULATE_SAL = False           !   [Boolean] default = False</span>
<span id="L923">                                ! If true, calculate self-attraction and loading.</span>
<span id="L924">USE_HA = False                  !   [Boolean] default = False</span>
<span id="L925">                                ! If true, perform inline harmonic analysis.</span>
<span id="L926">BE = 0.6                        !   [nondim] default = 0.6</span>
<span id="L927">                                ! If SPLIT is true, BE determines the relative weighting of a 2nd-order</span>
<span id="L928">                                ! Runga-Kutta baroclinic time stepping scheme (0.5) and a backward Euler scheme</span>
<span id="L929">                                ! (1) that is used for the Coriolis and inertial terms.  BE may be from 0.5 to</span>
<span id="L930">                                ! 1, but instability may occur near 0.5. BE is also applicable if SPLIT is false</span>
<span id="L931">                                ! and USE_RK2 is true.</span>
<span id="L932">BEGW = 0.0                      !   [nondim] default = 0.0</span>
<span id="L933">                                ! If SPLIT is true, BEGW is a number from 0 to 1 that controls the extent to</span>
<span id="L934">                                ! which the treatment of gravity waves is forward-backward (0) or simulated</span>
<span id="L935">                                ! backward Euler (1).  0 is almost always used. If SPLIT is false and USE_RK2 is</span>
<span id="L936">                                ! true, BEGW can be between 0 and 0.5 to damp gravity waves.</span>
<span id="L937">SET_DTBT_USE_BT_CONT = False    !   [Boolean] default = False</span>
<span id="L938">                                ! If true, use BT_CONT to calculate DTBT if possible.</span>
<span id="L939">SPLIT_BOTTOM_STRESS = False     !   [Boolean] default = False</span>
<span id="L940">                                ! If true, provide the bottom stress calculated by the vertical viscosity to the</span>
<span id="L941">                                ! barotropic solver.</span>
<span id="L942">BT_USE_LAYER_FLUXES = True      !   [Boolean] default = True</span>
<span id="L943">                                ! If true, use the summed layered fluxes plus an adjustment due to the change in</span>
<span id="L944">                                ! the barotropic velocity in the barotropic continuity equation.</span>
<span id="L945">BT_ADJ_CORR_MASS_SRC = True     !   [Boolean] default = True</span>
<span id="L946">                                ! If true, recalculates the barotropic mass source after predictor step. This</span>
<span id="L947">                                ! should make little difference in the deep ocean but appears to help for</span>
<span id="L948">                                ! vanished layers. If false, uses the same mass source as from the predictor</span>
<span id="L949">                                ! step.</span>
<span id="L950">STORE_CORIOLIS_ACCEL = True     !   [Boolean] default = True</span>
<span id="L951">                                ! If true, calculate the Coriolis accelerations at the end of each timestep for</span>
<span id="L952">                                ! use in the predictor step of the next split RK2 timestep.</span>
<span id="L953">FPMIX = False                   !   [Boolean] default = False</span>
<span id="L954">                                ! If true, add non-local momentum flux increments and diffuse down the Eulerian</span>
<span id="L955">                                ! gradient.</span>
<span id="L956">VISC_REM_BUG = True             !   [Boolean] default = False</span>
<span id="L957">                                ! If true, visc_rem_[uv] in split mode is incorrectly calculated or accounted</span>
<span id="L958">                                ! for in two places. This parameter controls the defaults of two individual</span>
<span id="L959">                                ! flags, VISC_REM_TIMESTEP_BUG in MOM_dynamics_split_RK2(b) and</span>
<span id="L960">                                ! VISC_REM_BT_WEIGHT_BUG in MOM_barotropic.</span>
<span id="L961">VISC_REM_TIMESTEP_BUG = True    !   [Boolean] default = True</span>
<span id="L962">                                ! If true, recover a bug that uses dt_pred rather than dt in vertvisc_remnant()</span>
<span id="L963">                                ! at the end of predictor stage for the following continuity() and btstep()</span>
<span id="L964">                                ! calls in the corrector step. Default of this flag is set by VISC_REM_BUG</span>
<span id="L965"></span>
<span id="L966">! === module MOM_continuity_PPM ===</span>
<span id="L967">MONOTONIC_CONTINUITY = False    !   [Boolean] default = False</span>
<span id="L968">                                ! If true, CONTINUITY_PPM uses the Colella and Woodward monotonic limiter.  The</span>
<span id="L969">                                ! default (false) is to use a simple positive definite limiter.</span>
<span id="L970">SIMPLE_2ND_PPM_CONTINUITY = False !   [Boolean] default = False</span>
<span id="L971">                                ! If true, CONTINUITY_PPM uses a simple 2nd order (arithmetic mean)</span>
<span id="L972">                                ! interpolation of the edge values. This may give better PV conservation</span>
<span id="L973">                                ! properties. While it formally reduces the accuracy of the continuity solver</span>
<span id="L974">                                ! itself in the strongly advective limit, it does not reduce the overall order</span>
<span id="L975">                                ! of accuracy of the dynamic core.</span>
<span id="L976">UPWIND_1ST_CONTINUITY = False   !   [Boolean] default = False</span>
<span id="L977">                                ! If true, CONTINUITY_PPM becomes a 1st-order upwind continuity solver.  This</span>
<span id="L978">                                ! scheme is highly diffusive but may be useful for debugging or in single-column</span>
<span id="L979">                                ! mode where its minimal stencil is useful.</span>
<span id="L980">ETA_TOLERANCE = 5.0E-10         !   [m] default = 5.0E-10</span>
<span id="L981">                                ! The tolerance for the differences between the barotropic and baroclinic</span>
<span id="L982">                                ! estimates of the sea surface height due to the fluxes through each face.  The</span>
<span id="L983">                                ! total tolerance for SSH is 4 times this value.  The default is</span>
<span id="L984">                                ! 0.5*NK*ANGSTROM, and this should not be set less than about</span>
<span id="L985">                                ! 10^-15*MAXIMUM_DEPTH.</span>
<span id="L986">VELOCITY_TOLERANCE = 3.0E+08    !   [m s-1] default = 3.0E+08</span>
<span id="L987">                                ! The tolerance for barotropic velocity discrepancies between the barotropic</span>
<span id="L988">                                ! solution and  the sum of the layer thicknesses.</span>
<span id="L989">CONT_PPM_AGGRESS_ADJUST = False !   [Boolean] default = False</span>
<span id="L990">                                ! If true, allow the adjusted velocities to have a relative CFL change up to</span>
<span id="L991">                                ! 0.5.</span>
<span id="L992">CONT_PPM_VOLUME_BASED_CFL = False !   [Boolean] default = False</span>
<span id="L993">                                ! If true, use the ratio of the open face lengths to the tracer cell areas when</span>
<span id="L994">                                ! estimating CFL numbers.  The default is set by CONT_PPM_AGGRESS_ADJUST.</span>
<span id="L995">CONTINUITY_CFL_LIMIT = 0.5      !   [nondim] default = 0.5</span>
<span id="L996">                                ! The maximum CFL of the adjusted velocities.</span>
<span id="L997">CONT_PPM_BETTER_ITER = True     !   [Boolean] default = True</span>
<span id="L998">                                ! If true, stop corrective iterations using a velocity based criterion and only</span>
<span id="L999">                                ! stop if the iteration is better than all predecessors.</span>
<span id="L1000">CONT_PPM_USE_VISC_REM_MAX = True !   [Boolean] default = True</span>
<span id="L1001">                                ! If true, use more appropriate limiting bounds for corrections in strongly</span>
<span id="L1002">                                ! viscous columns.</span>
<span id="L1003">CONT_PPM_MARGINAL_FACE_AREAS = True !   [Boolean] default = True</span>
<span id="L1004">                                ! If true, use the marginal face areas from the continuity solver for use as the</span>
<span id="L1005">                                ! weights in the barotropic solver. Otherwise use the transport averaged areas.</span>
<span id="L1006">CONT_USE_H_MARG_MIN = False     !   [Boolean] default = False</span>
<span id="L1007">                                ! If true, the marginal thickness used and returned from continuity is bounded</span>
<span id="L1008">                                ! from below by a sub-roundoff value.  Otherwise the minimum is a large negative</span>
<span id="L1009">                                ! value to recreate previous answers.</span>
<span id="L1010"></span>
<span id="L1011">! === module MOM_CoriolisAdv ===</span>
<span id="L1012">NOSLIP = False                  !   [Boolean] default = False</span>
<span id="L1013">                                ! If true, no slip boundary conditions are used; otherwise free slip boundary</span>
<span id="L1014">                                ! conditions are assumed. The implementation of the free slip BCs on a C-grid is</span>
<span id="L1015">                                ! much cleaner than the no slip BCs. The use of free slip BCs is strongly</span>
<span id="L1016">                                ! encouraged, and no slip BCs are not used with the biharmonic viscosity.</span>
<span id="L1017">CORIOLIS_EN_DIS = False         !   [Boolean] default = False</span>
<span id="L1018">                                ! If true, two estimates of the thickness fluxes are used to estimate the</span>
<span id="L1019">                                ! Coriolis term, and the one that dissipates energy relative to the other one is</span>
<span id="L1020">                                ! used.</span>
<span id="L1021">CORIOLIS_SCHEME = &quot;SADOURNY75_ENERGY&quot; ! default = &quot;SADOURNY75_ENERGY&quot;</span>
<span id="L1022">                                ! CORIOLIS_SCHEME selects the discretization for the Coriolis terms. Valid</span>
<span id="L1023">                                ! values are:</span>
<span id="L1024">                                !    SADOURNY75_ENERGY - Sadourny, 1975; energy cons.</span>
<span id="L1025">                                !    ARAKAWA_HSU90     - Arakawa &amp; Hsu, 1990</span>
<span id="L1026">                                !    SADOURNY75_ENSTRO - Sadourny, 1975; enstrophy cons.</span>
<span id="L1027">                                !    ARAKAWA_LAMB81    - Arakawa &amp; Lamb, 1981; En. + Enst.</span>
<span id="L1028">                                !    ARAKAWA_LAMB_BLEND - A blend of Arakawa &amp; Lamb with</span>
<span id="L1029">                                !                         Arakawa &amp; Hsu and Sadourny energy</span>
<span id="L1030">                                !    WENOVI5TH_PV_ENSTRO   - 5th-order WENO PV enstrophy</span>
<span id="L1031">                                !    WENOVI3RD_PV_ENSTRO   - 3rd-order WENO PV enstrophy</span>
<span id="L1032">                                !    WENOVI7TH_PV_ENSTRO  - 7th-order WENO PV enstrophy</span>
<span id="L1033">BOUND_CORIOLIS = True           !   [Boolean] default = False</span>
<span id="L1034">                                ! If true, the Coriolis terms at u-points are bounded by the four estimates of</span>
<span id="L1035">                                ! (f+rv)v from the four neighboring v-points, and similarly at v-points.  This</span>
<span id="L1036">                                ! option would have no effect on the SADOURNY Coriolis scheme if it were</span>
<span id="L1037">                                ! possible to use centered difference thickness fluxes.</span>
<span id="L1038">KE_SCHEME = &quot;KE_ARAKAWA&quot;        ! default = &quot;KE_ARAKAWA&quot;</span>
<span id="L1039">                                ! KE_SCHEME selects the discretization for acceleration due to the kinetic</span>
<span id="L1040">                                ! energy gradient. Valid values are:</span>
<span id="L1041">                                !    KE_ARAKAWA, KE_SIMPLE_GUDONOV, KE_GUDONOV, KE_UP3</span>
<span id="L1042">PV_ADV_SCHEME = &quot;PV_ADV_CENTERED&quot; ! default = &quot;PV_ADV_CENTERED&quot;</span>
<span id="L1043">                                ! PV_ADV_SCHEME selects the discretization for PV advection. Valid values are:</span>
<span id="L1044">                                !    PV_ADV_CENTERED - centered (aka Sadourny, 75)</span>
<span id="L1045">                                !    PV_ADV_UPWIND1  - upwind, first order</span>
<span id="L1046"></span>
<span id="L1047">! === module MOM_PressureForce ===</span>
<span id="L1048">ANALYTIC_FV_PGF = True          !   [Boolean] default = True</span>
<span id="L1049">                                ! If true the pressure gradient forces are calculated with a finite volume form</span>
<span id="L1050">                                ! that analytically integrates the equations of state in pressure to avoid any</span>
<span id="L1051">                                ! possibility of numerical thermobaric instability, as described in Adcroft et</span>
<span id="L1052">                                ! al., O. Mod. (2008).</span>
<span id="L1053"></span>
<span id="L1054">! === module MOM_PressureForce_FV ===</span>
<span id="L1055">RHO_PGF_REF = 1031.0            !   [kg m-3] default = 1031.0</span>
<span id="L1056">                                ! The reference density that is subtracted off when calculating pressure</span>
<span id="L1057">                                ! gradient forces.  Its inverse is subtracted off of specific volumes when in</span>
<span id="L1058">                                ! non-Boussinesq mode.  The default is RHO_0.</span>
<span id="L1059">RHO_PGF_REF_BUG = True          !   [Boolean] default = True</span>
<span id="L1060">                                ! If true, recover a bug that RHO_0 (the mean seawater density in Boussinesq</span>
<span id="L1061">                                ! mode) and RHO_PGF_REF (the subtracted reference density in finite volume</span>
<span id="L1062">                                ! pressure gradient forces) are incorrectly interchanged in several instances in</span>
<span id="L1063">                                ! Boussinesq mode.</span>
<span id="L1064">SSH_IN_EOS_PRESSURE_FOR_PGF = False !   [Boolean] default = False</span>
<span id="L1065">                                ! If true, include contributions from the sea surface height in the height-based</span>
<span id="L1066">                                ! pressure used in the equation of state calculations for the Boussinesq</span>
<span id="L1067">                                ! pressure gradient forces, including adjustments for atmospheric or sea-ice</span>
<span id="L1068">                                ! pressure.</span>
<span id="L1069">MASS_WEIGHT_IN_PRESSURE_GRADIENT = False !   [Boolean] default = False</span>
<span id="L1070">                                ! If true, use mass weighting when interpolating T/S for integrals near the</span>
<span id="L1071">                                ! bathymetry in FV pressure gradient calculations.</span>
<span id="L1072">MASS_WEIGHT_IN_PRESSURE_GRADIENT_TOP = False !   [Boolean] default = False</span>
<span id="L1073">                                ! If true and MASS_WEIGHT_IN_PRESSURE_GRADIENT is true, use mass weighting when</span>
<span id="L1074">                                ! interpolating T/S for integrals near the top of the water column in FV</span>
<span id="L1075">                                ! pressure gradient calculations.</span>
<span id="L1076">MASS_WEIGHT_IN_PGF_VANISHED_ONLY = False !   [Boolean] default = False</span>
<span id="L1077">                                ! If true, use mass weighting when interpolating T/S for integrals only if one</span>
<span id="L1078">                                ! side is vanished according to RESET_INTXPA_H_NONVANISHED.</span>
<span id="L1079">USE_INACCURATE_PGF_RHO_ANOM = False !   [Boolean] default = False</span>
<span id="L1080">                                ! If true, use a form of the PGF that uses the reference density in an</span>
<span id="L1081">                                ! inaccurate way. This is not recommended.</span>
<span id="L1082">RECONSTRUCT_FOR_PRESSURE = False !   [Boolean] default = False</span>
<span id="L1083">                                ! If True, use vertical reconstruction of T &amp; S within the integrals of the FV</span>
<span id="L1084">                                ! pressure gradient calculation. If False, use the constant-by-layer algorithm.</span>
<span id="L1085">                                ! The default is set by USE_REGRIDDING.</span>
<span id="L1086">PRESSURE_RECONSTRUCTION_SCHEME = 1 ! default = 1</span>
<span id="L1087">                                ! Order of vertical reconstruction of T/S to use in the integrals within the FV</span>
<span id="L1088">                                ! pressure gradient calculation.</span>
<span id="L1089">                                !  0: PCM or no reconstruction.</span>
<span id="L1090">                                !  1: PLM reconstruction.</span>
<span id="L1091">                                !  2: PPM reconstruction.</span>
<span id="L1092">                                !  3: PLM with least squares slope.</span>
<span id="L1093">BOUNDARY_EXTRAPOLATION_PRESSURE = True !   [Boolean] default = True</span>
<span id="L1094">                                ! If true, the reconstruction of T &amp; S for pressure in boundary cells is</span>
<span id="L1095">                                ! extrapolated, rather than using PCM in these cells. If true, the same order</span>
<span id="L1096">                                ! polynomial is used as is used for the interior cells.</span>
<span id="L1097">USE_STANLEY_PGF = False         !   [Boolean] default = False</span>
<span id="L1098">                                ! If true, turn on Stanley SGS T variance parameterization in PGF code.</span>
<span id="L1099"></span>
<span id="L1100">! === module MOM_Zanna_Bolton ===</span>
<span id="L1101">USE_ZB2020 = False              !   [Boolean] default = False</span>
<span id="L1102">                                ! If true, turns on Zanna-Bolton-2020 (ZB) subgrid momentum parameterization of</span>
<span id="L1103">                                ! mesoscale eddies.</span>
<span id="L1104"></span>
<span id="L1105">! === module MOM_hor_visc ===</span>
<span id="L1106">USE_CIRCULATION_IN_HORVISC = False !   [Boolean] default = False</span>
<span id="L1107">                                ! Use circulation theorem to compute vorticity in horvisc module (for ZB20 or</span>
<span id="L1108">                                ! Leith)</span>
<span id="L1109">USE_CONT_THICKNESS = False      !   [Boolean] default = False</span>
<span id="L1110">                                ! If true, use thickness at velocity points from continuity solver. This option</span>
<span id="L1111">                                ! currently only works with split mode.</span>
<span id="L1112">LAPLACIAN = True                !   [Boolean] default = False</span>
<span id="L1113">                                ! If true, use a Laplacian horizontal viscosity.</span>
<span id="L1114">KH = 25.0                       !   [m2 s-1] default = 0.0</span>
<span id="L1115">                                ! The background Laplacian horizontal viscosity.</span>
<span id="L1116">KH_BG_MIN = 0.0                 !   [m2 s-1] default = 0.0</span>
<span id="L1117">                                ! The minimum value allowed for Laplacian horizontal viscosity, KH.</span>
<span id="L1118">KH_VEL_SCALE = 0.003            !   [m s-1] default = 0.0</span>
<span id="L1119">                                ! The velocity scale which is multiplied by the grid spacing to calculate the</span>
<span id="L1120">                                ! Laplacian viscosity. The final viscosity is the largest of this scaled</span>
<span id="L1121">                                ! viscosity, the Smagorinsky and Leith viscosities, and KH.</span>
<span id="L1122">KH_SIN_LAT = 0.0                !   [m2 s-1] default = 0.0</span>
<span id="L1123">                                ! The amplitude of a latitudinally-dependent background viscosity of the form</span>
<span id="L1124">                                ! KH_SIN_LAT*(SIN(LAT)**KH_PWR_OF_SINE).</span>
<span id="L1125">SMAGORINSKY_KH = True           !   [Boolean] default = False</span>
<span id="L1126">                                ! If true, use a Smagorinsky nonlinear eddy viscosity.</span>
<span id="L1127">SMAG_LAP_CONST = 0.15           !   [nondim] default = 0.0</span>
<span id="L1128">                                ! The nondimensional Laplacian Smagorinsky constant, often 0.15.</span>
<span id="L1129">LEITH_KH = False                !   [Boolean] default = False</span>
<span id="L1130">                                ! If true, use a Leith nonlinear eddy viscosity.</span>
<span id="L1131">BOUND_KH = True                 !   [Boolean] default = True</span>
<span id="L1132">                                ! If true, the Laplacian coefficient is locally limited to be stable.</span>
<span id="L1133">EY24_EBT_BS = False             !   [Boolean] default = False</span>
<span id="L1134">                                ! If true, use the backscatter scheme (EBT mode with kill switch) developed by</span>
<span id="L1135">                                ! Yankovsky et al. (2024).</span>
<span id="L1136">ANISOTROPIC_VISCOSITY = False   !   [Boolean] default = False</span>
<span id="L1137">                                ! If true, allow anistropic viscosity in the Laplacian horizontal viscosity.</span>
<span id="L1138">ADD_LES_VISCOSITY = False       !   [Boolean] default = False</span>
<span id="L1139">                                ! If true, adds the viscosity from Smagorinsky and Leith to the background</span>
<span id="L1140">                                ! viscosity instead of taking the maximum.</span>
<span id="L1141">BIHARMONIC = True               !   [Boolean] default = True</span>
<span id="L1142">                                ! If true, use a biharmonic horizontal viscosity. BIHARMONIC may be used with</span>
<span id="L1143">                                ! LAPLACIAN.</span>
<span id="L1144">AH = 0.0                        !   [m4 s-1] default = 0.0</span>
<span id="L1145">                                ! The background biharmonic horizontal viscosity.</span>
<span id="L1146">AH_VEL_SCALE = 0.003            !   [m s-1] default = 0.0</span>
<span id="L1147">                                ! The velocity scale which is multiplied by the cube of the grid spacing to</span>
<span id="L1148">                                ! calculate the biharmonic viscosity. The final viscosity is the largest of this</span>
<span id="L1149">                                ! scaled viscosity, the Smagorinsky and Leith viscosities, and AH.</span>
<span id="L1150">AH_TIME_SCALE = 0.0             !   [s] default = 0.0</span>
<span id="L1151">                                ! A time scale whose inverse is multiplied by the fourth power of the grid</span>
<span id="L1152">                                ! spacing to calculate biharmonic viscosity. The final viscosity is the largest</span>
<span id="L1153">                                ! of all viscosity formulations in use. 0.0 means that it&#x27;s not used.</span>
<span id="L1154">SMAGORINSKY_AH = True           !   [Boolean] default = False</span>
<span id="L1155">                                ! If true, use a biharmonic Smagorinsky nonlinear eddy viscosity.</span>
<span id="L1156">LEITH_AH = False                !   [Boolean] default = False</span>
<span id="L1157">                                ! If true, use a biharmonic Leith nonlinear eddy viscosity.</span>
<span id="L1158">USE_LEITHY = False              !   [Boolean] default = False</span>
<span id="L1159">                                ! If true, use a biharmonic Leith nonlinear eddy viscosity together with a</span>
<span id="L1160">                                ! harmonic backscatter.</span>
<span id="L1161">BOUND_AH = True                 !   [Boolean] default = True</span>
<span id="L1162">                                ! If true, the biharmonic coefficient is locally limited to be stable.</span>
<span id="L1163">RE_AH = 0.0                     !   [nondim] default = 0.0</span>
<span id="L1164">                                ! If nonzero, the biharmonic coefficient is scaled so that the biharmonic</span>
<span id="L1165">                                ! Reynolds number is equal to this.</span>
<span id="L1166">BACKSCATTER_UNDERBOUND = False  !   [Boolean] default = False</span>
<span id="L1167">                                ! If true, the bounds on the biharmonic viscosity are allowed to increase where</span>
<span id="L1168">                                ! the Laplacian viscosity is negative (due to backscatter parameterizations)</span>
<span id="L1169">                                ! beyond the largest timestep-dependent stable values of biharmonic viscosity</span>
<span id="L1170">                                ! when no Laplacian viscosity is applied.  The default is true for historical</span>
<span id="L1171">                                ! reasons, but this option probably should not be used because it can contribute</span>
<span id="L1172">                                ! to numerical instabilities.</span>
<span id="L1173">SMAG_BI_CONST = 0.06            !   [nondim] default = 0.0</span>
<span id="L1174">                                ! The nondimensional biharmonic Smagorinsky constant, typically 0.015 - 0.06.</span>
<span id="L1175">BOUND_CORIOLIS_BIHARM = True    !   [Boolean] default = True</span>
<span id="L1176">                                ! If true use a viscosity that increases with the square of the velocity shears,</span>
<span id="L1177">                                ! so that the resulting viscous drag is of comparable magnitude to the Coriolis</span>
<span id="L1178">                                ! terms when the velocity differences between adjacent grid points is</span>
<span id="L1179">                                ! 0.5*BOUND_CORIOLIS_VEL.  The default is the value of BOUND_CORIOLIS (or</span>
<span id="L1180">                                ! false).</span>
<span id="L1181">BOUND_CORIOLIS_VEL = 10.0       !   [m s-1] default = 10.0</span>
<span id="L1182">                                ! The velocity scale at which BOUND_CORIOLIS_BIHARM causes the biharmonic drag</span>
<span id="L1183">                                ! to have comparable magnitude to the Coriolis acceleration.  The default is set</span>
<span id="L1184">                                ! by MAXVEL.</span>
<span id="L1185">USE_LAND_MASK_FOR_HVISC = True  !   [Boolean] default = True</span>
<span id="L1186">                                ! If true, use the land mask for the computation of thicknesses at velocity</span>
<span id="L1187">                                ! locations. This eliminates the dependence on arbitrary values over land or</span>
<span id="L1188">                                ! outside of the domain.</span>
<span id="L1189">HORVISC_BOUND_COEF = 0.8        !   [nondim] default = 0.8</span>
<span id="L1190">                                ! The nondimensional coefficient of the ratio of the viscosity bounds to the</span>
<span id="L1191">                                ! theoretical maximum for stability without considering other terms.</span>
<span id="L1192">USE_KH_BG_2D = False            !   [Boolean] default = False</span>
<span id="L1193">                                ! If true, read a file containing 2-d background harmonic viscosities. The final</span>
<span id="L1194">                                ! viscosity is the maximum of the other terms and this background value.</span>
<span id="L1195">FRICTWORK_BUG = False           !   [Boolean] default = False</span>
<span id="L1196">                                ! If true, retain an answer-changing bug in calculating the FrictWork, which</span>
<span id="L1197">                                ! cancels the h in thickness flux and the h at velocity point. This is not</span>
<span id="L1198">                                ! recommended.</span>
<span id="L1199">OBC_SPECIFIED_STRAIN_BUG = True !   [Boolean] default = True</span>
<span id="L1200">                                ! If true, recover a bug that specified shear strain option at open boundaries</span>
<span id="L1201">                                ! cannot be applied.</span>
<span id="L1202"></span>
<span id="L1203">! === module MOM_vert_friction ===</span>
<span id="L1204">VERT_FRICTION_ANSWER_DATE = 99991231 ! default = 99991231</span>
<span id="L1205">                                ! The vintage of the order of arithmetic and expressions in the viscous</span>
<span id="L1206">                                ! calculations.  Values below 20190101 recover the answers from the end of 2018,</span>
<span id="L1207">                                ! while higher values use expressions that do not use an arbitrary hard-coded</span>
<span id="L1208">                                ! maximum viscous coupling coefficient between layers.  Values below 20230601</span>
<span id="L1209">                                ! recover a form of the viscosity within the mixed layer that breaks up the</span>
<span id="L1210">                                ! magnitude of the wind stress in some non-Boussinesq cases.</span>
<span id="L1211">DIRECT_STRESS = True            !   [Boolean] default = False</span>
<span id="L1212">                                ! If true, the wind stress is distributed over the topmost HMIX_STRESS of fluid</span>
<span id="L1213">                                ! (like in HYCOM), and an added mixed layer viscosity or a physically based</span>
<span id="L1214">                                ! boundary layer turbulence parameterization is not needed for stability.</span>
<span id="L1215">VERTVISC_OBC_STRESS_BUG = True  !   [Boolean] default = True</span>
<span id="L1216">                                ! If true, recover a bug that applies the surface wind stress as a boundary</span>
<span id="L1217">                                ! condition at open boundary points in vertvisc.</span>
<span id="L1218">FIXED_DEPTH_LOTW_ML = False     !   [Boolean] default = False</span>
<span id="L1219">                                ! If true, use a Law-of-the-wall prescription for the mixed layer viscosity</span>
<span id="L1220">                                ! within a boundary layer that is the lesser of HMIX_FIXED and the total depth</span>
<span id="L1221">                                ! of the ocean in a column.</span>
<span id="L1222">LOTW_VISCOUS_ML_FLOOR = False   !   [Boolean] default = False</span>
<span id="L1223">                                ! If true, use a Law-of-the-wall prescription to set a lower bound on the</span>
<span id="L1224">                                ! viscous coupling between layers within the surface boundary layer, based the</span>
<span id="L1225">                                ! distance of interfaces from the surface.  This only acts when there are large</span>
<span id="L1226">                                ! changes in the thicknesses of successive layers or when the viscosity is set</span>
<span id="L1227">                                ! externally and the wind stress has subsequently increased.</span>
<span id="L1228">VON_KARMAN_CONST = 0.41         !   [nondim] default = 0.41</span>
<span id="L1229">                                ! The value the von Karman constant as used for mixed layer viscosity.</span>
<span id="L1230">HARMONIC_VISC = True            !   [Boolean] default = False</span>
<span id="L1231">                                ! If true, use the harmonic mean thicknesses for calculating the vertical</span>
<span id="L1232">                                ! viscosity.</span>
<span id="L1233">HARMONIC_BL_SCALE = 0.0         !   [nondim] default = 0.0</span>
<span id="L1234">                                ! A scale to determine when water is in the boundary layers based solely on</span>
<span id="L1235">                                ! harmonic mean thicknesses for the purpose of determining the extent to which</span>
<span id="L1236">                                ! the thicknesses used in the viscosities are upwinded.</span>
<span id="L1237">HMIX_FIXED = 20.0               !   [m]</span>
<span id="L1238">                                ! The prescribed depth over which the near-surface viscosity and diffusivity are</span>
<span id="L1239">                                ! elevated when the bulk mixed layer is not used.</span>
<span id="L1240">HMIX_STRESS = 20.0              !   [m] default = 20.0</span>
<span id="L1241">                                ! The depth over which the wind stress is applied if DIRECT_STRESS is true.</span>
<span id="L1242">USE_GL90_IN_SSW = False         !   [Boolean] default = False</span>
<span id="L1243">                                ! If true, use simpler method to calculate 1/N^2 in GL90 vertical viscosity</span>
<span id="L1244">                                ! coefficient. This method is valid in stacked shallow water mode.</span>
<span id="L1245">KV_ML_INVZ2 = 0.0               !   [m2 s-1] default = 0.0</span>
<span id="L1246">                                ! An extra kinematic viscosity in a mixed layer of thickness HMIX_FIXED, with</span>
<span id="L1247">                                ! the actual viscosity scaling as 1/(z*HMIX_FIXED)^2, where z is the distance</span>
<span id="L1248">                                ! from the surface, to allow for finite wind stresses to be transmitted through</span>
<span id="L1249">                                ! infinitesimally thin surface layers.  This is an older option for numerical</span>
<span id="L1250">                                ! convenience without a strong physical basis, and its use is now discouraged.</span>
<span id="L1251">CFL_TRUNCATE = 0.5              !   [nondim] default = 0.5</span>
<span id="L1252">                                ! The value of the CFL number that will cause velocity components to be</span>
<span id="L1253">                                ! truncated; instability can occur past 0.5.</span>
<span id="L1254">CFL_REPORT_FOLLOW = False       !   [Boolean] default = False</span>
<span id="L1255">                                ! Whether the reporting CFL should follow the current value of the truncation</span>
<span id="L1256">                                ! CFL (which may change if the truncation value is ramping over time).</span>
<span id="L1257">CFL_REPORT = 0.5                !   [nondim] default = 0.5</span>
<span id="L1258">                                ! The value of the CFL number that causes accelerations to be reported; the</span>
<span id="L1259">                                ! default is CFL_TRUNCATE.</span>
<span id="L1260">CFL_TRUNCATE_RAMP_TIME = 0.0    !   [s] default = 0.0</span>
<span id="L1261">                                ! The time over which the CFL truncation value is ramped up at the beginning of</span>
<span id="L1262">                                ! the run.</span>
<span id="L1263">CFL_TRUNCATE_START = 0.0        !   [nondim] default = 0.0</span>
<span id="L1264">                                ! The start value of the truncation CFL number used when ramping up CFL_TRUNC.</span>
<span id="L1265">STOKES_MIXING_COMBINED = False  !   [Boolean] default = False</span>
<span id="L1266">                                ! Flag to use Stokes drift Mixing via the Lagrangian  current (Eulerian plus</span>
<span id="L1267">                                ! Stokes drift).  Still needs work and testing, so not recommended for use.</span>
<span id="L1268">VEL_UNDERFLOW = 0.0             !   [m s-1] default = 0.0</span>
<span id="L1269">                                ! A negligibly small velocity magnitude below which velocity components are set</span>
<span id="L1270">                                ! to 0.  A reasonable value might be 1e-30 m/s, which is less than an Angstrom</span>
<span id="L1271">                                ! divided by the age of the universe.</span>
<span id="L1272"></span>
<span id="L1273">! === module MOM_barotropic ===</span>
<span id="L1274">USE_BT_CONT_TYPE = True         !   [Boolean] default = True</span>
<span id="L1275">                                ! If true, use a structure with elements that describe effective face areas from</span>
<span id="L1276">                                ! the summed continuity solver as a function the barotropic flow in coupling</span>
<span id="L1277">                                ! between the barotropic and baroclinic flow.  This is only used if SPLIT is</span>
<span id="L1278">                                ! true.</span>
<span id="L1279">INTEGRAL_BT_CONTINUITY = False  !   [Boolean] default = False</span>
<span id="L1280">                                ! If true, use the time-integrated velocity over the barotropic steps to</span>
<span id="L1281">                                ! determine the integrated transports used to update the continuity equation.</span>
<span id="L1282">                                ! Otherwise the transports are the sum of the transports based on a series of</span>
<span id="L1283">                                ! instantaneous velocities and the BT_CONT_TYPE for transports.  This is only</span>
<span id="L1284">                                ! valid if USE_BT_CONT_TYPE = True.</span>
<span id="L1285">BOUND_BT_CORRECTION = True      !   [Boolean] default = False</span>
<span id="L1286">                                ! If true, the corrective pseudo mass-fluxes into the barotropic solver are</span>
<span id="L1287">                                ! limited to values that require less than maxCFL_BT_cont to be accommodated.</span>
<span id="L1288">BT_CONT_CORR_BOUNDS = True      !   [Boolean] default = True</span>
<span id="L1289">                                ! If true, and BOUND_BT_CORRECTION is true, use the BT_cont_type variables to</span>
<span id="L1290">                                ! set limits determined by MAXCFL_BT_CONT on the CFL number of the velocities</span>
<span id="L1291">                                ! that are likely to be driven by the corrective mass fluxes.</span>
<span id="L1292">ADJUST_BT_CONT = False          !   [Boolean] default = False</span>
<span id="L1293">                                ! If true, adjust the curve fit to the BT_cont type that is used by the</span>
<span id="L1294">                                ! barotropic solver to match the transport about which the flow is being</span>
<span id="L1295">                                ! linearized.</span>
<span id="L1296">GRADUAL_BT_ICS = False          !   [Boolean] default = False</span>
<span id="L1297">                                ! If true, adjust the initial conditions for the barotropic solver to the values</span>
<span id="L1298">                                ! from the layered solution over a whole timestep instead of instantly. This is</span>
<span id="L1299">                                ! a decent approximation to the inclusion of sum(u dh_dt) while also correcting</span>
<span id="L1300">                                ! for truncation errors.</span>
<span id="L1301">BT_USE_VISC_REM_U_UH0 = False   !   [Boolean] default = False</span>
<span id="L1302">                                ! If true, use the viscous remnants when estimating the barotropic velocities</span>
<span id="L1303">                                ! that were used to calculate uh0 and vh0.  False is probably the better choice.</span>
<span id="L1304">NONLIN_BT_CONT_UPDATE_PERIOD = 1 ! default = 1</span>
<span id="L1305">                                ! If NONLINEAR_BT_CONTINUITY is true, this is the number of barotropic time</span>
<span id="L1306">                                ! steps between updates to the face areas, or 0 to update only before the</span>
<span id="L1307">                                ! barotropic stepping.</span>
<span id="L1308">BT_PROJECT_VELOCITY = True      !   [Boolean] default = False</span>
<span id="L1309">                                ! If true, step the barotropic velocity first and project out the velocity</span>
<span id="L1310">                                ! tendency by 1+BEBT when calculating the transport.  The default (false) is to</span>
<span id="L1311">                                ! use a predictor continuity step to find the pressure field, and then to do a</span>
<span id="L1312">                                ! corrector continuity step using a weighted average of the old and new</span>
<span id="L1313">                                ! velocities, with weights of (1-BEBT) and BEBT.</span>
<span id="L1314">BT_NONLIN_STRESS = False        !   [Boolean] default = False</span>
<span id="L1315">                                ! If true, use the full depth of the ocean at the start of the barotropic step</span>
<span id="L1316">                                ! when calculating the surface stress contribution to the barotropic</span>
<span id="L1317">                                ! acclerations.  Otherwise use the depth based on bathyT.</span>
<span id="L1318">DYNAMIC_SURFACE_PRESSURE = False !   [Boolean] default = False</span>
<span id="L1319">                                ! If true, add a dynamic pressure due to a viscous ice shelf, for instance.</span>
<span id="L1320">BT_CORIOLIS_SCALE = 1.0         !   [nondim] default = 1.0</span>
<span id="L1321">                                ! A factor by which the barotropic Coriolis anomaly terms are scaled.</span>
<span id="L1322">BAROTROPIC_ANSWER_DATE = 99991231 ! default = 99991231</span>
<span id="L1323">                                ! The vintage of the expressions in the barotropic solver. Values below 20190101</span>
<span id="L1324">                                ! recover the answers from the end of 2018, while higher values use more</span>
<span id="L1325">                                ! efficient or general expressions.</span>
<span id="L1326">VISC_REM_BT_WEIGHT_BUG = True   !   [Boolean] default = True</span>
<span id="L1327">                                ! If true, recover a bug in barotropic solver that uses an unnormalized weight</span>
<span id="L1328">                                ! function for vertical averages of baroclinic velocity and forcing. Default of</span>
<span id="L1329">                                ! this flag is set by VISC_REM_BUG.</span>
<span id="L1330">DTBT_RESTART_BUG = True         !   [Boolean] default = True</span>
<span id="L1331">                                ! If true, recover a bug where the barotropic timestep DTBT read from a restart</span>
<span id="L1332">                                ! file is immediately overridden by a recalculation on the first dynamics step.</span>
<span id="L1333">TIDAL_SAL_FLATHER = False       !   [Boolean] default = False</span>
<span id="L1334">                                ! If true, then apply adjustments to the external gravity wave speed used with</span>
<span id="L1335">                                ! the Flather OBC routine consistent with the barotropic solver. This applies to</span>
<span id="L1336">                                ! cases with  tidal forcing using the scalar self-attraction approximation. The</span>
<span id="L1337">                                ! default is currently False in order to retain previous answers but should be</span>
<span id="L1338">                                ! set to True for new experiments</span>
<span id="L1339">SADOURNY = True                 !   [Boolean] default = True</span>
<span id="L1340">                                ! If true, the Coriolis terms are discretized with the Sadourny (1975) energy</span>
<span id="L1341">                                ! conserving scheme, otherwise the Arakawa &amp; Hsu scheme is used.  If the</span>
<span id="L1342">                                ! internal deformation radius is not resolved, the Sadourny scheme should</span>
<span id="L1343">                                ! probably be used.</span>
<span id="L1344">BT_THICK_SCHEME = &quot;FROM_BT_CONT&quot; ! default = &quot;FROM_BT_CONT&quot;</span>
<span id="L1345">                                ! A string describing the scheme that is used to set the open face areas used</span>
<span id="L1346">                                ! for barotropic transport and the relative weights of the accelerations. Valid</span>
<span id="L1347">                                ! values are:</span>
<span id="L1348">                                !    ARITHMETIC - arithmetic mean layer thicknesses</span>
<span id="L1349">                                !    HARMONIC - harmonic mean layer thicknesses</span>
<span id="L1350">                                !    HYBRID (the default) - use arithmetic means for</span>
<span id="L1351">                                !       layers above the shallowest bottom, the harmonic</span>
<span id="L1352">                                !       mean for layers below, and a weighted average for</span>
<span id="L1353">                                !       layers that straddle that depth</span>
<span id="L1354">                                !    FROM_BT_CONT - use the average thicknesses kept</span>
<span id="L1355">                                !       in the h_u and h_v fields of the BT_cont_type</span>
<span id="L1356">BT_STRONG_DRAG = False          !   [Boolean] default = False</span>
<span id="L1357">                                ! If true, use a stronger estimate of the retarding effects of strong bottom</span>
<span id="L1358">                                ! drag, by making it implicit with the barotropic time-step instead of implicit</span>
<span id="L1359">                                ! with the baroclinic time-step and dividing by the number of barotropic steps.</span>
<span id="L1360">BT_LINEAR_WAVE_DRAG = False     !   [Boolean] default = False</span>
<span id="L1361">                                ! If true, apply a linear drag to the barotropic velocities, using rates set by</span>
<span id="L1362">                                ! lin_drag_u &amp; _v divided by the depth of the ocean.  This was introduced to</span>
<span id="L1363">                                ! facilitate tide modeling.</span>
<span id="L1364">BT_LINEAR_FREQ_DRAG = False     !   [Boolean] default = False</span>
<span id="L1365">                                ! If true, apply frequency-dependent drag to the tidal velocities. The streaming</span>
<span id="L1366">                                ! band-pass filter must be turned on.</span>
<span id="L1367">CLIP_BT_VELOCITY = False        !   [Boolean] default = False</span>
<span id="L1368">                                ! If true, limit any velocity components that exceed CFL_TRUNCATE.  This should</span>
<span id="L1369">                                ! only be used as a desperate debugging measure.</span>
<span id="L1370">MAXCFL_BT_CONT = 0.25           !   [nondim] default = 0.25</span>
<span id="L1371">                                ! The maximum permitted CFL number associated with the barotropic accelerations</span>
<span id="L1372">                                ! from the summed velocities times the time-derivatives of thicknesses.</span>
<span id="L1373">DT_BT_FILTER = -0.25            !   [sec or nondim] default = -0.25</span>
<span id="L1374">                                ! A time-scale over which the barotropic mode solutions are filtered, in seconds</span>
<span id="L1375">                                ! if positive, or as a fraction of DT if negative. When used this can never be</span>
<span id="L1376">                                ! taken to be longer than 2*dt.  Set this to 0 to apply no filtering.</span>
<span id="L1377">G_BT_EXTRA = 0.0                !   [nondim] default = 0.0</span>
<span id="L1378">                                ! A nondimensional factor by which gtot is enhanced.</span>
<span id="L1379">SSH_EXTRA = 10.0                !   [m] default = 10.0</span>
<span id="L1380">                                ! An estimate of how much higher SSH might get, for use in calculating the safe</span>
<span id="L1381">                                ! external wave speed. The default is the minimum of 10 m or 5% of</span>
<span id="L1382">                                ! MAXIMUM_DEPTH.</span>
<span id="L1383">LINEARIZED_BT_CORIOLIS = True   !   [Boolean] default = True</span>
<span id="L1384">                                ! If true use the bottom depth instead of the total water column thickness in</span>
<span id="L1385">                                ! the barotropic Coriolis term calculations.</span>
<span id="L1386">BEBT = 0.2                      !   [nondim] default = 0.1</span>
<span id="L1387">                                ! BEBT determines whether the barotropic time stepping uses the forward-backward</span>
<span id="L1388">                                ! time-stepping scheme or a backward Euler scheme. BEBT is valid in the range</span>
<span id="L1389">                                ! from 0 (for a forward-backward treatment of nonrotating gravity waves) to 1</span>
<span id="L1390">                                ! (for a backward Euler treatment). In practice, BEBT must be greater than about</span>
<span id="L1391">                                ! 0.05.</span>
<span id="L1392">DTBT = -0.95                    !   [s or nondim] default = -0.98</span>
<span id="L1393">                                ! The barotropic time step, in s. DTBT is only used with the split explicit time</span>
<span id="L1394">                                ! stepping. To set the time step automatically based the maximum stable value</span>
<span id="L1395">                                ! use 0, or a negative value gives the fraction of the stable value. Setting</span>
<span id="L1396">                                ! DTBT to 0 is the same as setting it to -0.98. The value of DTBT that will</span>
<span id="L1397">                                ! actually be used is an integer fraction of DT, rounding down.</span>
<span id="L1398">BT_USE_OLD_CORIOLIS_BRACKET_BUG = False !   [Boolean] default = False</span>
<span id="L1399">                                ! If True, use an order of operations that is not bitwise rotationally symmetric</span>
<span id="L1400">                                ! in the meridional Coriolis term of the barotropic solver.</span>
<span id="L1401">MASK_COASTAL_PRESSURE_FORCE = False !   [Boolean] default = False</span>
<span id="L1402">                                ! If true, use the land masks to zero out the diagnosed barotropic pressure</span>
<span id="L1403">                                ! gradient accelerations at coastal or land points.  This changes diagnostics</span>
<span id="L1404">                                ! and improves the reproducibility of certain debugging checksums, but it does</span>
<span id="L1405">                                ! not alter the solutions themselves.</span>
<span id="L1406"></span>
<span id="L1407">! === module MOM_mixed_layer_restrat ===</span>
<span id="L1408">MIXEDLAYER_RESTRAT = False      !   [Boolean] default = False</span>
<span id="L1409">                                ! If true, a density-gradient dependent re-stratifying flow is imposed in the</span>
<span id="L1410">                                ! mixed layer. Can be used in ALE mode without restriction but in layer mode can</span>
<span id="L1411">                                ! only be used if BULKMIXEDLAYER is true.</span>
<span id="L1412"></span>
<span id="L1413">! === module MOM_diagnostics ===</span>
<span id="L1414">DIAG_EBT_MONO_N2_COLUMN_FRACTION = 0.0 !   [nondim] default = 0.0</span>
<span id="L1415">                                ! The lower fraction of water column over which N2 is limited as monotonic for</span>
<span id="L1416">                                ! the purposes of calculating the equivalent barotropic wave speed.</span>
<span id="L1417">DIAG_EBT_MONO_N2_DEPTH = -1.0   !   [m] default = -1.0</span>
<span id="L1418">                                ! The depth below which N2 is limited as monotonic for the purposes of</span>
<span id="L1419">                                ! calculating the equivalent barotropic wave speed.</span>
<span id="L1420">INTERNAL_WAVE_SPEED_TOL = 0.001 !   [nondim] default = 0.001</span>
<span id="L1421">                                ! The fractional tolerance for finding the wave speeds.</span>
<span id="L1422">INTERNAL_WAVE_SPEED_MIN = 0.0   !   [m s-1] default = 0.0</span>
<span id="L1423">                                ! A floor in the first mode speed below which 0 used instead.</span>
<span id="L1424">INTERNAL_WAVE_SPEED_BETTER_EST = True !   [Boolean] default = True</span>
<span id="L1425">                                ! If true, use a more robust estimate of the first mode wave speed as the</span>
<span id="L1426">                                ! starting point for iterations.</span>
<span id="L1427">INTWAVE_REMAPPING_USE_OM4_SUBCELLS = True !   [Boolean] default = True</span>
<span id="L1428">                                ! If true, use the OM4 remapping-via-subcells algorithm for calculating EBT</span>
<span id="L1429">                                ! structure. See REMAPPING_USE_OM4_SUBCELLS for details. We recommend setting</span>
<span id="L1430">                                ! this option to false.</span>
<span id="L1431"></span>
<span id="L1432">! === module MOM_diabatic_driver ===</span>
<span id="L1433">! The following parameters are used for diabatic processes.</span>
<span id="L1434">USE_LEGACY_DIABATIC_DRIVER = True !   [Boolean] default = True</span>
<span id="L1435">                                ! If true, use a legacy version of the diabatic subroutine. This is temporary</span>
<span id="L1436">                                ! and is needed to avoid change in answers.</span>
<span id="L1437">ENERGETICS_SFC_PBL = False      !   [Boolean] default = False</span>
<span id="L1438">                                ! If true, use an implied energetics planetary boundary layer scheme to</span>
<span id="L1439">                                ! determine the diffusivity and viscosity in the surface boundary layer.</span>
<span id="L1440">EPBL_IS_ADDITIVE = True         !   [Boolean] default = True</span>
<span id="L1441">                                ! If true, the diffusivity from ePBL is added to all other diffusivities.</span>
<span id="L1442">                                ! Otherwise, the larger of kappa-shear and ePBL diffusivities are used.</span>
<span id="L1443">INTERNAL_TIDES = False          !   [Boolean] default = False</span>
<span id="L1444">                                ! If true, use the code that advances a separate set of equations for the</span>
<span id="L1445">                                ! internal tide energy density.</span>
<span id="L1446">MASSLESS_MATCH_TARGETS = True   !   [Boolean] default = True</span>
<span id="L1447">                                ! If true, the temperature and salinity of massless layers are kept consistent</span>
<span id="L1448">                                ! with their target densities. Otherwise the properties of massless layers</span>
<span id="L1449">                                ! evolve diffusively to match massive neighboring layers.</span>
<span id="L1450">AGGREGATE_FW_FORCING = True     !   [Boolean] default = True</span>
<span id="L1451">                                ! If true, the net incoming and outgoing fresh water fluxes are combined and</span>
<span id="L1452">                                ! applied as either incoming or outgoing depending on the sign of the net. If</span>
<span id="L1453">                                ! false, the net incoming fresh water flux is added to the model and thereafter</span>
<span id="L1454">                                ! the net outgoing is removed from the topmost non-vanished layers of the</span>
<span id="L1455">                                ! updated state. This does not apply to submarine melt (srunoff) which is</span>
<span id="L1456">                                ! handled separately.</span>
<span id="L1457">MIX_BOUNDARY_TRACERS = True     !   [Boolean] default = True</span>
<span id="L1458">                                ! If true, mix the passive tracers in massless layers at the bottom into the</span>
<span id="L1459">                                ! interior as though a diffusivity of KD_MIN_TR were operating.</span>
<span id="L1460">KD_MIN_TR = 1.0E-05             !   [m2 s-1] default = 1.0E-05</span>
<span id="L1461">                                ! A minimal diffusivity that should always be applied to tracers, especially in</span>
<span id="L1462">                                ! massless layers near the bottom. The default is 0.1*KD.</span>
<span id="L1463">KD_BBL_TR = 0.0                 !   [m2 s-1] default = 0.0</span>
<span id="L1464">                                ! A bottom boundary layer tracer diffusivity that will allow for explicitly</span>
<span id="L1465">                                ! specified bottom fluxes. The entrainment at the bottom is at least</span>
<span id="L1466">                                ! sqrt(Kd_BBL_tr*dt) over the same distance.</span>
<span id="L1467">TRACER_TRIDIAG = False          !   [Boolean] default = False</span>
<span id="L1468">                                ! If true, use the passive tracer tridiagonal solver for T and S</span>
<span id="L1469">MINIMUM_FORCING_DEPTH = 0.001   !   [m] default = 0.001</span>
<span id="L1470">                                ! The smallest depth over which forcing can be applied. This only takes effect</span>
<span id="L1471">                                ! when near-surface layers become thin relative to this scale, in which case the</span>
<span id="L1472">                                ! forcing tendencies scaled down by distributing the forcing over this depth</span>
<span id="L1473">                                ! scale.</span>
<span id="L1474">EVAP_CFL_LIMIT = 0.8            !   [nondim] default = 0.8</span>
<span id="L1475">                                ! The largest fraction of a layer than can be lost to forcing (e.g. evaporation,</span>
<span id="L1476">                                ! sea-ice formation) in one time-step. The unused mass loss is passed down</span>
<span id="L1477">                                ! through the column.</span>
<span id="L1478">DIAG_MLD_DENSITY_DIFF = 0.1     !   [kg/m3] default = 0.1</span>
<span id="L1479">                                ! The density difference used to determine a diagnostic mixed layer depth,</span>
<span id="L1480">                                ! MLD_user, following the definition of Levitus 1982. The MLD is the depth at</span>
<span id="L1481">                                ! which the density is larger than the surface density by the specified amount.</span>
<span id="L1482">DIAG_DEPTH_SUBML_N2 = 50.0      !   [m] default = 50.0</span>
<span id="L1483">                                ! The distance over which to calculate a diagnostic of the stratification at the</span>
<span id="L1484">                                ! base of the mixed layer.</span>
<span id="L1485"></span>
<span id="L1486">! === module MOM_CVMix_KPP ===</span>
<span id="L1487">! This is the MOM wrapper to CVMix:KPP</span>
<span id="L1488">! See http://cvmix.github.io/</span>
<span id="L1489">USE_KPP = False                 !   [Boolean] default = False</span>
<span id="L1490">                                ! If true, turns on the [CVMix] KPP scheme of Large et al., 1994, to calculate</span>
<span id="L1491">                                ! diffusivities and non-local transport in the OBL.</span>
<span id="L1492"></span>
<span id="L1493">! === module MOM_CVMix_conv ===</span>
<span id="L1494">! Parameterization of enhanced mixing due to convection via CVMix</span>
<span id="L1495">USE_CVMix_CONVECTION = False    !   [Boolean] default = False</span>
<span id="L1496">                                ! If true, turns on the enhanced mixing due to convection via CVMix. This scheme</span>
<span id="L1497">                                ! increases diapycnal diffs./viscs. at statically unstable interfaces. Relevant</span>
<span id="L1498">                                ! parameters are contained in the CVMix_CONVECTION% parameter block.</span>
<span id="L1499"></span>
<span id="L1500">! === module MOM_entrain_diffusive ===</span>
<span id="L1501">MAX_ENT_IT = 20                 ! default = 5</span>
<span id="L1502">                                ! The maximum number of iterations that may be used to calculate the interior</span>
<span id="L1503">                                ! diapycnal entrainment.</span>
<span id="L1504">TOLERANCE_ENT = 1.0E-05         !   [m] default = 1.095445115010332E-05</span>
<span id="L1505">                                ! The tolerance with which to solve for entrainment values.</span>
<span id="L1506"></span>
<span id="L1507">! === module MOM_set_diffusivity ===</span>
<span id="L1508">FLUX_RI_MAX = 0.2               !   [nondim] default = 0.2</span>
<span id="L1509">                                ! The flux Richardson number where the stratification is large enough that N2 &gt;</span>
<span id="L1510">                                ! omega2.  The full expression for the Flux Richardson number is usually</span>
<span id="L1511">                                ! FLUX_RI_MAX*N2/(N2+OMEGA2).</span>
<span id="L1512">SET_DIFF_ANSWER_DATE = 99991231 ! default = 99991231</span>
<span id="L1513">                                ! The vintage of the order of arithmetic and expressions in the set diffusivity</span>
<span id="L1514">                                ! calculations.  Values below 20190101 recover the answers from the end of 2018,</span>
<span id="L1515">                                ! while higher values use updated and more robust forms of the same expressions.</span>
<span id="L1516">                                ! Values above 20250301 also use less confusing expressions to set the</span>
<span id="L1517">                                ! bottom-drag generated diffusivity when USE_LOTW_BBL_DIFFUSIVITY is false.</span>
<span id="L1518"></span>
<span id="L1519">! === module MOM_tidal_mixing ===</span>
<span id="L1520">! Vertical Tidal Mixing Parameterization</span>
<span id="L1521">USE_CVMix_TIDAL = False         !   [Boolean] default = False</span>
<span id="L1522">                                ! If true, turns on tidal mixing via CVMix</span>
<span id="L1523">INT_TIDE_DISSIPATION = False    !   [Boolean] default = False</span>
<span id="L1524">                                ! If true, use an internal tidal dissipation scheme to drive diapycnal mixing,</span>
<span id="L1525">                                ! along the lines of St. Laurent et al. (2002) and Simmons et al. (2004).</span>
<span id="L1526">ML_RADIATION = False            !   [Boolean] default = False</span>
<span id="L1527">                                ! If true, allow a fraction of TKE available from wind work to penetrate below</span>
<span id="L1528">                                ! the base of the mixed layer with a vertical decay scale determined by the</span>
<span id="L1529">                                ! minimum of: (1) The depth of the mixed layer, (2) an Ekman length scale.</span>
<span id="L1530">BBL_EFFIC = 0.2                 !   [nondim] default = 0.2</span>
<span id="L1531">                                ! The efficiency with which the energy extracted by bottom drag drives BBL</span>
<span id="L1532">                                ! diffusion.  This is only used if BOTTOMDRAGLAW is true.</span>
<span id="L1533">BBL_MIXING_MAX_DECAY = 200.0    !   [m] default = 200.0</span>
<span id="L1534">                                ! The maximum decay scale for the BBL diffusion, or 0 to allow the mixing to</span>
<span id="L1535">                                ! penetrate as far as stratification and rotation permit.  The default for now</span>
<span id="L1536">                                ! is 200 m. This is only used if BOTTOMDRAGLAW is true.</span>
<span id="L1537">BBL_MIXING_AS_MAX = True        !   [Boolean] default = True</span>
<span id="L1538">                                ! If true, take the maximum of the diffusivity from the BBL mixing and the other</span>
<span id="L1539">                                ! diffusivities. Otherwise, diffusivity from the BBL_mixing is simply added.</span>
<span id="L1540">USE_LOTW_BBL_DIFFUSIVITY = False !   [Boolean] default = False</span>
<span id="L1541">                                ! If true, uses a simple, imprecise but non-coordinate dependent, model of BBL</span>
<span id="L1542">                                ! mixing diffusivity based on Law of the Wall. Otherwise, uses the original BBL</span>
<span id="L1543">                                ! scheme.</span>
<span id="L1544">DRAG_DIFFUSIVITY_ANSWER_DATE = 20250101 ! default = 99991231</span>
<span id="L1545">                                ! The vintage of the order of arithmetic in the drag diffusivity calculations.</span>
<span id="L1546">                                ! Values above 20250301 use less confusing expressions to set the bottom-drag</span>
<span id="L1547">                                ! generated diffusivity when USE_LOTW_BBL_DIFFUSIVITY is false.</span>
<span id="L1548">DZ_BBL_AVG_MIN = 0.0            !   [m] default = 0.0</span>
<span id="L1549">                                ! A minimal distance over which to average to determine the average bottom</span>
<span id="L1550">                                ! boundary layer density.</span>
<span id="L1551">SIMPLE_TKE_TO_KD = False        !   [Boolean] default = False</span>
<span id="L1552">                                ! If true, uses a simple estimate of Kd/TKE that will work for arbitrary</span>
<span id="L1553">                                ! vertical coordinates. If false, calculates Kd/TKE and bounds based on exact</span>
<span id="L1554">                                ! energetics for an isopycnal layer-formulation.</span>
<span id="L1555"></span>
<span id="L1556">! === module MOM_bkgnd_mixing ===</span>
<span id="L1557">! Adding static vertical background mixing coefficients</span>
<span id="L1558">KD = 1.0E-04                    !   [m2 s-1] default = 0.0</span>
<span id="L1559">                                ! The background diapycnal diffusivity of density in the interior. Zero or the</span>
<span id="L1560">                                ! molecular value, ~1e-7 m2 s-1, may be used.</span>
<span id="L1561">KD_MIN = 1.0E-06                !   [m2 s-1] default = 1.0E-06</span>
<span id="L1562">                                ! The minimum diapycnal diffusivity.</span>
<span id="L1563">KD_ML_TOT = 1.0E-04             !   [m2 s-1] default = 1.0E-04</span>
<span id="L1564">                                ! The total diapcynal diffusivity in the surface mixed layer when there is not a</span>
<span id="L1565">                                ! physically based parameterization of mixing in the mixed layer, such as bulk</span>
<span id="L1566">                                ! mixed layer or KPP or ePBL.</span>
<span id="L1567">BRYAN_LEWIS_DIFFUSIVITY = False !   [Boolean] default = False</span>
<span id="L1568">                                ! If true, use a Bryan &amp; Lewis (JGR 1979) like tanh profile of background</span>
<span id="L1569">                                ! diapycnal diffusivity with depth. This is done via CVMix.</span>
<span id="L1570">HORIZ_VARYING_BACKGROUND = False !   [Boolean] default = False</span>
<span id="L1571">                                ! If true, apply vertically uniform, latitude-dependent background diffusivity,</span>
<span id="L1572">                                ! as described in Danabasoglu et al., 2012</span>
<span id="L1573">PRANDTL_BKGND = 1.0             !   [nondim] default = 1.0</span>
<span id="L1574">                                ! Turbulent Prandtl number used to convert vertical background diffusivities</span>
<span id="L1575">                                ! into viscosities.</span>
<span id="L1576">HENYEY_IGW_BACKGROUND = False   !   [Boolean] default = False</span>
<span id="L1577">                                ! If true, use a latitude-dependent scaling for the near surface background</span>
<span id="L1578">                                ! diffusivity, as described in Harrison &amp; Hallberg, JPO 2008.</span>
<span id="L1579">KD_TANH_LAT_FN = False          !   [Boolean] default = False</span>
<span id="L1580">                                ! If true, use a tanh dependence of Kd_sfc on latitude, like CM2.1/CM2M.  There</span>
<span id="L1581">                                ! is no physical justification for this form, and it can not be used with</span>
<span id="L1582">                                ! HENYEY_IGW_BACKGROUND.</span>
<span id="L1583">KD_MAX = -1.0                   !   [m2 s-1] default = -1.0</span>
<span id="L1584">                                ! The maximum permitted increment for the diapycnal diffusivity from TKE-based</span>
<span id="L1585">                                ! parameterizations, or a negative value for no limit.</span>
<span id="L1586">KD_ADD = 0.0                    !   [m2 s-1] default = 0.0</span>
<span id="L1587">                                ! A uniform diapycnal diffusivity that is added everywhere without any filtering</span>
<span id="L1588">                                ! or scaling.</span>
<span id="L1589">USER_CHANGE_DIFFUSIVITY = False !   [Boolean] default = False</span>
<span id="L1590">                                ! If true, call user-defined code to change the diffusivity.</span>
<span id="L1591">DISSIPATION_MIN = 0.0           !   [W m-3] default = 0.0</span>
<span id="L1592">                                ! The minimum dissipation by which to determine a lower bound of Kd (a floor).</span>
<span id="L1593">DISSIPATION_N0 = 0.0            !   [W m-3] default = 0.0</span>
<span id="L1594">                                ! The intercept when N=0 of the N-dependent expression used to set a minimum</span>
<span id="L1595">                                ! dissipation by which to determine a lower bound of Kd (a floor): A in eps_min</span>
<span id="L1596">                                ! = A + B*N.</span>
<span id="L1597">DISSIPATION_N1 = 0.0            !   [J m-3] default = 0.0</span>
<span id="L1598">                                ! The coefficient multiplying N, following Gargett, used to set a minimum</span>
<span id="L1599">                                ! dissipation by which to determine a lower bound of Kd (a floor): B in eps_min</span>
<span id="L1600">                                ! = A + B*N</span>
<span id="L1601">DISSIPATION_KD_MIN = 0.0        !   [m2 s-1] default = 0.0</span>
<span id="L1602">                                ! The minimum vertical diffusivity applied as a floor.</span>
<span id="L1603">DOUBLE_DIFFUSION = False        !   [Boolean] default = False</span>
<span id="L1604">                                ! If true, increase diffusivities for temperature or salinity based on the</span>
<span id="L1605">                                ! double-diffusive parameterization described in Large et al. (1994).</span>
<span id="L1606"></span>
<span id="L1607">! === module MOM_kappa_shear ===</span>
<span id="L1608">! Parameterization of shear-driven turbulence following Jackson, Hallberg and Legg, JPO 2008</span>
<span id="L1609">USE_JACKSON_PARAM = True        !   [Boolean] default = False</span>
<span id="L1610">                                ! If true, use the Jackson-Hallberg-Legg (JPO 2008) shear mixing</span>
<span id="L1611">                                ! parameterization.</span>
<span id="L1612">VERTEX_SHEAR = False            !   [Boolean] default = False</span>
<span id="L1613">                                ! If true, do the calculations of the shear-driven mixing at the cell vertices</span>
<span id="L1614">                                ! (i.e., the vorticity points).</span>
<span id="L1615">VERTEX_SHEAR_THICKNESS_MEAN = False !   [Boolean] default = False</span>
<span id="L1616">                                ! If true, apply thickness weighting to horizontal averagings of diffusivity to</span>
<span id="L1617">                                ! tracer points in the kappa shear solver.</span>
<span id="L1618">RINO_CRIT = 0.25                !   [nondim] default = 0.25</span>
<span id="L1619">                                ! The critical Richardson number for shear mixing.</span>
<span id="L1620">SHEARMIX_RATE = 0.089           !   [nondim] default = 0.089</span>
<span id="L1621">                                ! A nondimensional rate scale for shear-driven entrainment. Jackson et al find</span>
<span id="L1622">                                ! values in the range of 0.085-0.089.</span>
<span id="L1623">MAX_RINO_IT = 25                !   [nondim] default = 50</span>
<span id="L1624">                                ! The maximum number of iterations that may be used to estimate the Richardson</span>
<span id="L1625">                                ! number driven mixing.</span>
<span id="L1626">KD_KAPPA_SHEAR_0 = 1.0E-04      !   [m2 s-1] default = 1.0E-04</span>
<span id="L1627">                                ! The background diffusivity that is used to smooth the density and shear</span>
<span id="L1628">                                ! profiles before solving for the diffusivities.  The default is the greater of</span>
<span id="L1629">                                ! KD and 1e-7 m2 s-1.</span>
<span id="L1630">KD_SEED_KAPPA_SHEAR = 1.0       !   [m2 s-1] default = 1.0</span>
<span id="L1631">                                ! A moderately large seed value of diapycnal diffusivity that is used as a</span>
<span id="L1632">                                ! starting turbulent diffusivity in the iterations to find an energetically</span>
<span id="L1633">                                ! constrained solution for the shear-driven diffusivity.</span>
<span id="L1634">KD_TRUNC_KAPPA_SHEAR = 1.0E-06  !   [m2 s-1] default = 1.0E-06</span>
<span id="L1635">                                ! The value of shear-driven diffusivity that is considered negligible and is</span>
<span id="L1636">                                ! rounded down to 0. The default is 1% of KD_KAPPA_SHEAR_0.</span>
<span id="L1637">FRI_CURVATURE = -0.97           !   [nondim] default = -0.97</span>
<span id="L1638">                                ! The nondimensional curvature of the function of the Richardson number in the</span>
<span id="L1639">                                ! kappa source term in the Jackson et al. scheme.</span>
<span id="L1640">TKE_N_DECAY_CONST = 0.24        !   [nondim] default = 0.24</span>
<span id="L1641">                                ! The coefficient for the decay of TKE due to stratification (i.e. proportional</span>
<span id="L1642">                                ! to N*tke). The values found by Jackson et al. are 0.24-0.28.</span>
<span id="L1643">TKE_SHEAR_DECAY_CONST = 0.14    !   [nondim] default = 0.14</span>
<span id="L1644">                                ! The coefficient for the decay of TKE due to shear (i.e. proportional to</span>
<span id="L1645">                                ! |S|*tke). The values found by Jackson et al. are 0.14-0.12.</span>
<span id="L1646">KAPPA_BUOY_SCALE_COEF = 0.82    !   [nondim] default = 0.82</span>
<span id="L1647">                                ! The coefficient for the buoyancy length scale in the kappa equation.  The</span>
<span id="L1648">                                ! values found by Jackson et al. are in the range of 0.81-0.86.</span>
<span id="L1649">KAPPA_N_OVER_S_SCALE_COEF2 = 0.0 !   [nondim] default = 0.0</span>
<span id="L1650">                                ! The square of the ratio of the coefficients of the buoyancy and shear scales</span>
<span id="L1651">                                ! in the diffusivity equation, Set this to 0 (the default) to eliminate the</span>
<span id="L1652">                                ! shear scale. This is only used if USE_JACKSON_PARAM is true.</span>
<span id="L1653">LZ_RESCALE = 1.0                !   [nondim] default = 1.0</span>
<span id="L1654">                                ! A coefficient to rescale the distance to the nearest solid boundary. This</span>
<span id="L1655">                                ! adjustment is to account for regions where 3 dimensional turbulence prevents</span>
<span id="L1656">                                ! the growth of shear instabilities [nondim].</span>
<span id="L1657">KAPPA_SHEAR_TOL_ERR = 0.1       !   [nondim] default = 0.1</span>
<span id="L1658">                                ! The fractional error in kappa that is tolerated. Iteration stops when changes</span>
<span id="L1659">                                ! between subsequent iterations are smaller than this everywhere in a column.</span>
<span id="L1660">                                ! The peak diffusivities usually converge most rapidly, and have much smaller</span>
<span id="L1661">                                ! errors than this.</span>
<span id="L1662">TKE_BACKGROUND = 0.0            !   [m2 s-2] default = 0.0</span>
<span id="L1663">                                ! A background level of TKE used in the first iteration of the kappa equation.</span>
<span id="L1664">                                ! TKE_BACKGROUND could be 0.</span>
<span id="L1665">KAPPA_SHEAR_ELIM_MASSLESS = True !   [Boolean] default = True</span>
<span id="L1666">                                ! If true, massless layers are merged with neighboring massive layers in this</span>
<span id="L1667">                                ! calculation.  The default is true and I can think of no good reason why it</span>
<span id="L1668">                                ! should be false. This is only used if USE_JACKSON_PARAM is true.</span>
<span id="L1669">MAX_KAPPA_SHEAR_IT = 13         ! default = 13</span>
<span id="L1670">                                ! The maximum number of iterations that may be used to estimate the</span>
<span id="L1671">                                ! time-averaged diffusivity.</span>
<span id="L1672">PRANDTL_TURB = 1.0              !   [nondim] default = 1.0</span>
<span id="L1673">                                ! The turbulent Prandtl number applied to shear instability.</span>
<span id="L1674">KAPPA_SHEAR_MAX_KAP_SRC_CHG = 10.0 !   [nondim] default = 10.0</span>
<span id="L1675">                                ! The maximum permitted increase in the kappa source within an iteration</span>
<span id="L1676">                                ! relative to the local source; this must be greater than 1.  The lower limit</span>
<span id="L1677">                                ! for the permitted fractional decrease is (1 - 0.5/kappa_src_max_chg).  These</span>
<span id="L1678">                                ! limits could perhaps be made dynamic with an improved iterative solver.</span>
<span id="L1679">KAPPA_SHEAR_ITER_BUG = False    !   [Boolean] default = False</span>
<span id="L1680">                                ! If true, use an older, dimensionally inconsistent estimate of the derivative</span>
<span id="L1681">                                ! of diffusivity with energy in the Newton&#x27;s method iteration.  The bug causes</span>
<span id="L1682">                                ! undercorrections when dz &gt; 1 m.</span>
<span id="L1683">KAPPA_SHEAR_ALL_LAYER_TKE_BUG = False !   [Boolean] default = False</span>
<span id="L1684">                                ! If true, report back the latest estimate of TKE instead of the time average</span>
<span id="L1685">                                ! TKE when there is mass in all layers.  Otherwise always report the time</span>
<span id="L1686">                                ! averaged TKE, as is currently done when there are some massless layers.</span>
<span id="L1687">USE_RESTRICTIVE_TOLERANCE_CHECK = False !   [Boolean] default = False</span>
<span id="L1688">                                ! If true, uses the more restrictive tolerance check to determine if a timestep</span>
<span id="L1689">                                ! is acceptable for the KS_it outer iteration loop.  False uses the original</span>
<span id="L1690">                                ! less restrictive check.</span>
<span id="L1691"></span>
<span id="L1692">! === module MOM_CVMix_shear ===</span>
<span id="L1693">! Parameterization of shear-driven turbulence via CVMix (various options)</span>
<span id="L1694">USE_LMD94 = False               !   [Boolean] default = False</span>
<span id="L1695">                                ! If true, use the Large-McWilliams-Doney (JGR 1994) shear mixing</span>
<span id="L1696">                                ! parameterization.</span>
<span id="L1697">USE_PP81 = False                !   [Boolean] default = False</span>
<span id="L1698">                                ! If true, use the Pacanowski and Philander (JPO 1981) shear mixing</span>
<span id="L1699">                                ! parameterization.</span>
<span id="L1700"></span>
<span id="L1701">! === module MOM_CVMix_ddiff ===</span>
<span id="L1702">! Parameterization of mixing due to double diffusion processes via CVMix</span>
<span id="L1703">USE_CVMIX_DDIFF = False         !   [Boolean] default = False</span>
<span id="L1704">                                ! If true, turns on double diffusive processes via CVMix. Note that double</span>
<span id="L1705">                                ! diffusive processes on viscosity are ignored in CVMix, see</span>
<span id="L1706">                                ! http://cvmix.github.io/ for justification.</span>
<span id="L1707"></span>
<span id="L1708">! === module MOM_diabatic_aux ===</span>
<span id="L1709">! The following parameters are used for auxiliary diabatic processes.</span>
<span id="L1710">DO_BRINE_PLUME = False          !   [Boolean] default = False</span>
<span id="L1711">                                ! If true, use a brine plume parameterization from Nguyen et al., 2009.</span>
<span id="L1712"></span>
<span id="L1713">! === module MOM_regularize_layers ===</span>
<span id="L1714">REGULARIZE_SURFACE_LAYERS = False !   [Boolean] default = False</span>
<span id="L1715">                                ! If defined, vertically restructure the near-surface layers when they have too</span>
<span id="L1716">                                ! much lateral variations to allow for sensible lateral barotropic transports.</span>
<span id="L1717"></span>
<span id="L1718">! === module MOM_tracer_advect ===</span>
<span id="L1719">TRACER_ADVECTION_SCHEME = &quot;PLM&quot; ! default = &quot;PLM&quot;</span>
<span id="L1720">                                ! The horizontal transport scheme for tracers:</span>
<span id="L1721">                                !   PLM    - Piecewise Linear Method</span>
<span id="L1722">                                !   PPM:H3 - Piecewise Parabolic Method (Huyhn 3rd order)</span>
<span id="L1723">                                !   PPM    - Piecewise Parabolic Method (Colella-Woodward)</span>
<span id="L1724"></span>
<span id="L1725">! === module MOM_tracer_hor_diff ===</span>
<span id="L1726">KHTR = 0.0                      !   [m2 s-1] default = 0.0</span>
<span id="L1727">                                ! The background along-isopycnal tracer diffusivity.</span>
<span id="L1728">KHTR_MIN = 0.0                  !   [m2 s-1] default = 0.0</span>
<span id="L1729">                                ! The minimum along-isopycnal tracer diffusivity.</span>
<span id="L1730">KHTR_MAX = 0.0                  !   [m2 s-1] default = 0.0</span>
<span id="L1731">                                ! The maximum along-isopycnal tracer diffusivity. Set to a positive value to</span>
<span id="L1732">                                ! activate.</span>
<span id="L1733">KHTR_PASSIVITY_COEFF = 0.0      !   [nondim] default = 0.0</span>
<span id="L1734">                                ! The coefficient that scales deformation radius over grid-spacing in passivity,</span>
<span id="L1735">                                ! where passivity is the ratio between along isopycnal mixing of tracers to</span>
<span id="L1736">                                ! thickness mixing. A non-zero value enables this parameterization.</span>
<span id="L1737">KHTR_PASSIVITY_MIN = 0.5        !   [nondim] default = 0.5</span>
<span id="L1738">                                ! The minimum passivity which is the ratio between along isopycnal mixing of</span>
<span id="L1739">                                ! tracers to thickness mixing.</span>
<span id="L1740">DIFFUSE_ML_TO_INTERIOR = False  !   [Boolean] default = False</span>
<span id="L1741">                                ! If true, enable epipycnal mixing between the surface boundary layer and the</span>
<span id="L1742">                                ! interior.</span>
<span id="L1743">CHECK_DIFFUSIVE_CFL = False     !   [Boolean] default = False</span>
<span id="L1744">                                ! If true, use enough iterations the diffusion to ensure that the diffusive</span>
<span id="L1745">                                ! equivalent of the CFL limit is not violated.  If false, always use the greater</span>
<span id="L1746">                                ! of 1 or MAX_TR_DIFFUSION_CFL iteration.</span>
<span id="L1747">MAX_TR_DIFFUSION_CFL = -1.0     !   [nondim] default = -1.0</span>
<span id="L1748">                                ! If positive, locally limit the along-isopycnal tracer diffusivity to keep the</span>
<span id="L1749">                                ! diffusive CFL locally at or below this value.  The number of diffusive</span>
<span id="L1750">                                ! iterations is often this value or the next greater integer.</span>
<span id="L1751">RECALC_NEUTRAL_SURF = False     !   [Boolean] default = False</span>
<span id="L1752">                                ! If true, then recalculate the neutral surfaces if the</span>
<span id="L1753">                                ! diffusive CFL is exceeded. If false, assume that the</span>
<span id="L1754">                                ! positions of the surfaces do not change</span>
<span id="L1755"></span>
<span id="L1756">! === module MOM_neutral_diffusion ===</span>
<span id="L1757">! This module implements neutral diffusion of tracers</span>
<span id="L1758">USE_NEUTRAL_DIFFUSION = False   !   [Boolean] default = False</span>
<span id="L1759">                                ! If true, enables the neutral diffusion module.</span>
<span id="L1760"></span>
<span id="L1761">! === module MOM_hor_bnd_diffusion ===</span>
<span id="L1762">! This module implements horizontal diffusion of tracers near boundaries</span>
<span id="L1763">USE_HORIZONTAL_BOUNDARY_DIFFUSION = False !   [Boolean] default = False</span>
<span id="L1764">                                ! If true, enables the horizontal boundary tracer&#x27;s diffusion module.</span>
<span id="L1765">OBSOLETE_DIAGNOSTIC_IS_FATAL = True !   [Boolean] default = True</span>
<span id="L1766">                                ! If an obsolete diagnostic variable appears in the diag_table, cause a FATAL</span>
<span id="L1767">                                ! error rather than issue a WARNING.</span>
<span id="L1768"></span>
<span id="L1769">! === module MOM_sum_output ===</span>
<span id="L1770">CALCULATE_APE = True            !   [Boolean] default = True</span>
<span id="L1771">                                ! If true, calculate the available potential energy of the interfaces.  Setting</span>
<span id="L1772">                                ! this to false reduces the memory footprint of high-PE-count models</span>
<span id="L1773">                                ! dramatically.</span>
<span id="L1774">WRITE_STOCKS = True             !   [Boolean] default = True</span>
<span id="L1775">                                ! If true, write the integrated tracer amounts to stdout when the energy files</span>
<span id="L1776">                                ! are written.</span>
<span id="L1777">MAXTRUNC = 10                   !   [truncations save_interval-1] default = 0</span>
<span id="L1778">                                ! The run will be stopped, and the day set to a very large value if the velocity</span>
<span id="L1779">                                ! is truncated more than MAXTRUNC times between energy saves.  Set MAXTRUNC to 0</span>
<span id="L1780">                                ! to stop if there is any truncation of velocities.</span>
<span id="L1781">MAX_ENERGY = 0.0                !   [m2 s-2] default = 0.0</span>
<span id="L1782">                                ! The maximum permitted average energy per unit mass; the model will be stopped</span>
<span id="L1783">                                ! if there is more energy than this.  If zero or negative, this is set to</span>
<span id="L1784">                                ! 10*MAXVEL^2.</span>
<span id="L1785">MAXVEL = 10.0                   !   [m s-1] default = 3.0E+08</span>
<span id="L1786">                                ! The maximum velocity allowed before the velocity components are truncated.</span>
<span id="L1787">ENERGYFILE = &quot;ocean.stats&quot;      ! default = &quot;ocean.stats&quot;</span>
<span id="L1788">                                ! The file to use to write the energies and globally summed diagnostics.</span>
<span id="L1789">DATE_STAMPED_STDOUT = False     !   [Boolean] default = True</span>
<span id="L1790">                                ! If true, use dates (not times) in messages to stdout</span>
<span id="L1791">ISO_DATE_STAMPED_STDOUT = False !   [Boolean] default = False</span>
<span id="L1792">                                ! If true, use ISO formatted dates in messages to stdout</span>
<span id="L1793">TIMEUNIT = 3600.0               !   [s] default = 8.64E+04</span>
<span id="L1794">                                ! The time unit in seconds a number of input fields</span>
<span id="L1795">READ_DEPTH_LIST = False         !   [Boolean] default = False</span>
<span id="L1796">                                ! Read the depth list from a file if it exists or create that file otherwise.</span>
<span id="L1797">DEPTH_LIST_MIN_INC = 1.0E-10    !   [m] default = 1.0E-10</span>
<span id="L1798">                                ! The minimum increment between the depths of the entries in the depth-list</span>
<span id="L1799">                                ! file.</span>
<span id="L1800">ENERGYSAVEDAYS = 0.5            !   [hours] default = 24.0</span>
<span id="L1801">                                ! The interval in units of TIMEUNIT between saves of the energies of the run and</span>
<span id="L1802">                                ! other globally summed diagnostics.</span>
<span id="L1803">ENERGYSAVEDAYS_GEOMETRIC = 0.0  !   [hours] default = 0.0</span>
<span id="L1804">                                ! The starting interval in units of TIMEUNIT for the first call to save the</span>
<span id="L1805">                                ! energies of the run and other globally summed diagnostics. The interval</span>
<span id="L1806">                                ! increases by a factor of 2. after each call to write_energy.</span>
<span id="L1807"></span>
<span id="L1808">! === module ocean_stochastics_init ===</span>
<span id="L1809">DO_SPPT = False                 !   [Boolean] default = False</span>
<span id="L1810">                                ! If true, then stochastically perturb the thermodynamic tendencies of T,S, and</span>
<span id="L1811">                                ! h.  Amplitude and correlations are controlled by the nam_stoch namelist in the</span>
<span id="L1812">                                ! UFS model only.</span>
<span id="L1813">DO_SKEB = False                 !   [Boolean] default = False</span>
<span id="L1814">                                ! If true, then stochastically perturb the currents using the stochastic kinetic</span>
<span id="L1815">                                ! energy backscatter scheme.</span>
<span id="L1816">PERT_EPBL = False               !   [Boolean] default = False</span>
<span id="L1817">                                ! If true, then stochastically perturb the kinetic energy production and</span>
<span id="L1818">                                ! dissipation terms.  Amplitude and correlations are controlled by the nam_stoch</span>
<span id="L1819">                                ! namelist in the UFS model only.</span>
<span id="L1820">STOCHASTICS_ANSWER_DATE = 20250101 ! default = 20250101</span>
<span id="L1821">                                ! The vintage of the order of arithmetic in the stochastics calculations.</span>
<span id="L1822">                                ! Values below 20250701 recover the answers from early in 2025, while higher</span>
<span id="L1823">                                ! values use expressions that have been refactored for rotational symmetry.</span>
<span id="L1824"></span>
<span id="L1825">! === module MOM_surface_forcing ===</span>
<span id="L1826">VARIABLE_WINDS = False          !   [Boolean] default = True</span>
<span id="L1827">                                ! If true, the winds vary in time after the initialization.</span>
<span id="L1828">VARIABLE_BUOYFORCE = False      !   [Boolean] default = True</span>
<span id="L1829">                                ! If true, the buoyancy forcing varies in time after the initialization of the</span>
<span id="L1830">                                ! model.</span>
<span id="L1831">BUOY_CONFIG = &quot;zero&quot;            ! default = &quot;zero&quot;</span>
<span id="L1832">                                ! The character string that indicates how buoyancy forcing is specified.  Valid</span>
<span id="L1833">                                ! options include (file), (data_override), (zero), (const), (linear), (MESO),</span>
<span id="L1834">                                ! (SCM_CVmix_tests), (BFB), (dumbbell), (USER) and (NONE).</span>
<span id="L1835">WIND_CONFIG = &quot;zero&quot;            ! default = &quot;zero&quot;</span>
<span id="L1836">                                ! The character string that indicates how wind forcing is specified.  Valid</span>
<span id="L1837">                                ! options include (file), (data_override), (2gyre), (1gyre), (gyres), (zero),</span>
<span id="L1838">                                ! (const), (Neverworld), (scurves), (ideal_hurr), (SCM_CVmix_tests) and (USER).</span>
<span id="L1839">RESTOREBUOY = False             !   [Boolean] default = False</span>
<span id="L1840">                                ! If true, the buoyancy fluxes drive the model back toward some specified</span>
<span id="L1841">                                ! surface state with a rate given by FLUXCONST.</span>
<span id="L1842">LATENT_HEAT_FUSION = 3.34E+05   !   [J/kg] default = 3.34E+05</span>
<span id="L1843">                                ! The latent heat of fusion.</span>
<span id="L1844">LATENT_HEAT_VAPORIZATION = 2.5E+06 !   [J/kg] default = 2.5E+06</span>
<span id="L1845">                                ! The latent heat of fusion.</span>
<span id="L1846">GUST_CONST = 0.0                !   [Pa] default = 0.0</span>
<span id="L1847">                                ! The background gustiness in the winds.</span>
<span id="L1848">USTAR_GUSTLESS_BUG = False      !   [Boolean] default = False</span>
<span id="L1849">                                ! If true include a bug in the time-averaging of the gustless wind friction</span>
<span id="L1850">                                ! velocity</span>
<span id="L1851">READ_GUST_2D = False            !   [Boolean] default = False</span>
<span id="L1852">                                ! If true, use a 2-dimensional gustiness supplied from an input file</span>
<span id="L1853"></span>
<span id="L1854">! === module MOM_restart ===</span>
<span id="L1855">USE_WAVES = False               !   [Boolean] default = False</span>
<span id="L1856">                                ! If true, enables surface wave modules.</span>
<span id="L1857"></span>
<span id="L1858">! === module MOM_main (MOM_driver) ===</span>
<span id="L1859">DT_FORCING = 600.0              !   [s] default = 120.0</span>
<span id="L1860">                                ! The time step for changing forcing, coupling with other components, or</span>
<span id="L1861">                                ! potentially writing certain diagnostics. The default value is given by DT.</span>
<span id="L1862">DAYMAX = 2.0                    !   [hours]</span>
<span id="L1863">                                ! The final time of the whole simulation, in units of TIMEUNIT seconds.  This</span>
<span id="L1864">                                ! also sets the potential end time of the present run segment if the end time is</span>
<span id="L1865">                                ! not set via ocean_solo_nml in input.nml.</span>
<span id="L1866">SINGLE_STEPPING_CALL = True     !   [Boolean] default = True</span>
<span id="L1867">                                ! If true, advance the state of MOM with a single step including both dynamics</span>
<span id="L1868">                                ! and thermodynamics.  If false the two phases are advanced with separate calls.</span>
<span id="L1869">RESTART_CONTROL = 3             ! default = 1</span>
<span id="L1870">                                ! An integer whose bits encode which restart files are written. Add 2 (bit 1)</span>
<span id="L1871">                                ! for a time-stamped file, and odd (bit 0) for a non-time-stamped file. A</span>
<span id="L1872">                                ! non-time-stamped restart file is saved at the end of the run segment for any</span>
<span id="L1873">                                ! non-negative value.</span>
<span id="L1874">RESTINT = 10.0                  !   [hours] default = 0.0</span>
<span id="L1875">                                ! The interval between saves of the restart file in units of TIMEUNIT.  Use 0</span>
<span id="L1876">                                ! (the default) to not save incremental restart files at all.</span>
<span id="L1877">WRITE_CPU_STEPS = 1000          ! default = 1000</span>
<span id="L1878">                                ! The number of coupled timesteps between writing the cpu time. If this is not</span>
<span id="L1879">                                ! positive, do not check cpu time, and the segment run-length can not be set via</span>
<span id="L1880">                                ! an elapsed CPU time.</span>
<span id="L1881"></span>
<span id="L1882">! === module MOM_write_cputime ===</span>
<span id="L1883">MAXCPU = -1.0                   !   [wall-clock seconds] default = -1.0</span>
<span id="L1884">                                ! The maximum amount of cpu time per processor for which MOM should run before</span>
<span id="L1885">                                ! saving a restart file and quitting with a return value that indicates that a</span>
<span id="L1886">                                ! further run is required to complete the simulation. If automatic restarts are</span>
<span id="L1887">                                ! not desired, use a negative value for MAXCPU.  MAXCPU has units of wall-clock</span>
<span id="L1888">                                ! seconds, so the actual CPU time used is larger by a factor of the number of</span>
<span id="L1889">                                ! processors used.</span>
<span id="L1890">CPU_TIME_FILE = &quot;CPU_stats&quot;     ! default = &quot;CPU_stats&quot;</span>
<span id="L1891">                                ! The file into which CPU time is written.</span>
<span id="L1892"></span>
<span id="L1893">! === module MOM_file_parser ===</span>
<span id="L1894">SEND_LOG_TO_STDOUT = False      !   [Boolean] default = False</span>
<span id="L1895">                                ! If true, all log messages are also sent to stdout.</span>
<span id="L1896">DOCUMENT_FILE = &quot;MOM_parameter_doc&quot; ! default = &quot;MOM_parameter_doc&quot;</span>
<span id="L1897">                                ! The basename for files where run-time parameters, their settings, units and</span>
<span id="L1898">                                ! defaults are documented. Blank will disable all parameter documentation.</span>
<span id="L1899">COMPLETE_DOCUMENTATION = True   !   [Boolean] default = True</span>
<span id="L1900">                                ! If true, all run-time parameters are documented in MOM_parameter_doc.all .</span>
<span id="L1901">MINIMAL_DOCUMENTATION = True    !   [Boolean] default = True</span>
<span id="L1902">                                ! If true, non-default run-time parameters are documented in</span>
<span id="L1903">                                ! MOM_parameter_doc.short .</span>
</pre>
