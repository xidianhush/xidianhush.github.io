# Input-Boosted CCIA — Graduation Project and Shared Reproduction Plan

Last updated: 2026-12-11

This is our working checklist for what has been done, what to do next, and how tutoring and simulation feedback guide the design. The graduation assignment defines the final target; the paper provides the reference architecture. Tasks are milestones rather than dated commitments because the school deadline is not announced and the student works when available.

## Reading and authorship convention

> [!info] Tutor — formatting convention, 2026-11-17
> **Student notes** preserve the student's own questions, reasoning and decisions, including historical mistakes. Formatting physical symbols does not endorse or correct the reasoning. **Tutor comments** give a separate interpretation or correction. The task/schedule tables and unmarked explanatory prose are the **tutor's editorial synthesis** of the conversation and recorded evidence; they are not verbatim student writing. Explicit source labels distinguish assignment requirements, paper references and user-reported evidence.
>
> Attribution uses the previously saved tutor revision and the latest shared file. Table alignment or line-wrapping changes alone do not establish authorship. Questions already paraphrased by the tutor are labelled as such; exact historical authorship cannot always be reconstructed. Future student additions can use a `Student notes` callout and tutor responses a separate `Tutor comment` callout.

## Scope and confirmed decisions

| Item | Current decision | Basis / limitation |
| --- | --- | --- |
| Final goal | Design a bioelectric electrode-sensing analog front end in 180 nm CMOS, including circuit design and layout | Supervisor's graduation assignment; layout-verification depth remains unknown |
| Reference | A Highly Power-Efficient Input-Boosted First Stage for Capacitively Coupled Chopper Instrumentation Amplifiers, DOI 10.1109/JSSC.2025.3564316 | Use the 180 nm implementation as the reference; identical node does not imply identical devices |
| Available PDK | SMIC_018_MMRF; registered library smic18mmrf | Model suitability, well options and low-current behavior still need verification |
| Initial supply | **$V_{DD}$ = 0.6 V, $V_{SS}$ = 0 V** | Explicitly confirmed by the student; 1 V was the intended alternative and 3 V was a typing error |
| Later supply tests | Explore toward 1 V after establishing the baseline | Whether specifications must hold throughout 0.5–1 V remains unresolved |
| Design ownership | Derive, simulate and justify final dimensions and circuit choices | Published dimensions/capacitors can be benchmark or initial candidates; they are not automatically final SMIC values |
| Scope order | First-stage principle and bias verification → full-amplifier schematic → layout | Clarify DRC/LVS/extraction/post-layout requirements before that phase; plan for verification availability |
| Whole-amplifier gain | Open-loop gain **>50 dB** (>316 V/V) | User clarification; the assignment text says ≥50 dB without specifying open-loop; closed-loop signal gain is separate |
| Current and power | No numerical assignment power ceiling has been supplied | Paper currents are exploratory baselines; record implemented bias and clock-power boundaries |
| Schedule | Work in manageable sessions; update after results | Deadline not announced; no fixed weekly commitment assumed |
| Language and operation | English; student operates Virtuoso and returns results | Tutor explains reasoning, calculations and UI steps, inspects evidence and revises next actions |

## How we update this file and tutor

- Read the latest file before editing; either collaborator may change it. Back up before edits and check for concurrent changes. The user's vault has automatic Git commit/push sync; do not manually alter that setup.
- Keep task IDs stable. Their numbering is a tracking system, not a mandatory sequence. Add subtasks rather than silently changing a completed task's scope.
- ✅ means completed with the stated evidence; ❌ means pending/unverified, not necessarily failed. “In progress” means started without completed evidence.
- Distinguish **visually checked**, **electrically verified**, **simulation completed**, and **specification achieved**. A completed simulation alone does not prove a specification.
- For each batch: explain purpose and predicted behavior → student operates → inspect schematic/settings/log/data → interpret the result → update the plan. Do not pause after every click.
- When debugging, state one hypothesis, make a controlled change and retain previous results. Revise the relevant bias, dimensions, test setup or budget rather than restarting all theory after every failure.
- Preserve existing projects, PDK/models and simulation data. Document ideal substitutions and excluded circuitry/power. Record each design parameter as paper-reported, derived, provisional or simulation-verified.
- For each result retain the cell/view, model path/section, simulator, corner, temperature, supply, body connections, analysis settings, stimulus, loading and a log/plot/data path. Update the checkpoint only with new evidence.

## Current checkpoint

| Area | Evidence so far | Remaining / next action |
| --- | --- | --- |
| Project and technology | Previously checked project/library creation and attachment to smic18mmrf; see 3.1–3.2 | Startup, output and model loading for this project remain unverified |
| Main schematic | Eight MOS devices placed and sized; branches/rails, $V_{ON}$/$V_{OP}$, $V_{IP}$/$V_{IN}$ and eight coupling capacitors reviewed in a 2026-10-24 screenshot | Historical visual evidence only; later live inspection showed apparently open capacitor terminals. 2026-11-17 Check and Save: 0 errors / 12 warnings. 2026-11-18 live read-only bridge audit CORRECTS the earlier reading: CG1-CG4 MINUS terminals ARE wired to the input-pair gates (net26/net16/net18/net11 = MP1P.G/MN1P.G/MP1N.G/MN1N.G), so H1 "open CG" is REFUTED (screenshot misread). The floating-G warnings belong to the four L=10u TAIL devices (MN2N/MN2P/MP2N/MP2P; gates net8/net13/net20/net23) whose bias circuit is not built yet (S3/S4 scope). All eight B terminals sit on single-member nets (net7/10/12/15/17/19/22/25) = true floating bulks: S2 repair ties NMOS B to vss! and PMOS B to vdd!. Input-pair gates are cap-only (no DC path): DC-bias intent must be checked against the paper before S2 closes. Backup at CCIA/backups/input_boosted_stage1_2026-11-17. |
| Device dimensions | $W=10\,\mu\mathrm{m}$ throughout; input $L=400\,\mathrm{nm}$, tail $L=10\,\mu\mathrm{m}$, $m=1$; right column mirrored | Paper reference sizes, not finalized through SMIC characterization |
| Missing circuits | No completed electrical verification | Four gate DC-bias paths, tail-gate biases, MOS bodies, replica/branch controls, testbench and loads remain to complete/check |
| Simulation/performance | **No reproduction simulation or amplifier specification has been validated** | First complete S0–S1 |
| Planning | 0.6 V baseline and >50 dB open-loop target confirmed | Supply range, measurement conditions and layout verification still need clarification |

Historical screenshot: codex-clipboard-b27a3791-1f8c-41a8-bf78-57a2b944a9e8.png. Current disk save state has not been independently verified. No new circuit inspection or simulation was performed during this planning revision.

## Session schedule — start here

**Tutor-proposed schedule, incorporating confirmed student decisions.**

This is the operational order. Detailed settings and completion criteria are in the linked task sections below; do one manageable batch and return evidence before expanding it. Every session remains pending until its own evidence is recorded.

| Session                | Tasks                         | Student operation                                                                                                      | Result to bring back / milestone                                                                          |               Status                |
| ---------------------- | ----------------------------- | ---------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------- | :---------------------------------: |
| **S0 — done**          | 3.3–3.4; 4.2.4e; 4.1.2a       | Preserve the existing design, inspect saved wiring, build separate `tb_n18_char` and inspect ADE model/output settings | Test schematic, n18 properties, Check and Save messages, model path/section and project-local output path | ✅ 2026-11-17 (repair findings open) |
| S1                     | 4.1.2b; DC part of 3.5        | Sweep $V_{GS}$, locate 12 nA if crossed, refine and obtain the operating point                                         | Current curve, $V_{GS}$/$V_{DS}$/$V_{SB}$/$I_D$/$g_m/g_{ds}$/$g_{mb}$, $g_m/I_D$, $g_m/g_{ds}$ and log    | ✅ done 2026-12-02 |
| S2                     | 4.1.2c–e                      | Sweep drain voltage/body bias; characterize p18 and long-channel tail devices in separate batches                      | Headroom/current-sensitivity curves and NMOS/PMOS characterization records                                | ✅ done 2026-12-09 |
| S3                     | 4.1.1; 4.2.3; 4.2.4c/e/f; 4.4 | Calculate branch current/headroom; complete a controlled-bias core and obtain DC points                                | All terminal voltages, branch currents and outputs; explain dimensions and any temporary controls         | ✅ 2026-12-11 (S3-A) |
| S4                     | 4.2.4a/b; 4.5–4.9             | Compare input paths; implement and test replica, separate branch controls and pseudo-resistors; recheck                | Demonstrated boosting under stated bias/load, realistic-bias startup/settling and robustness evidence     | ◀ next |
| S5 — multiple sessions | 5.1–5.7; 6.1–6.8              | Verify later stages, integrate feedback/chopping/impedance enhancement and assess system metrics                       | Repeatable full-amplifier measurements and revised budgets; then scope layout work                        |                  ❌                  |

## 1. Define requirements and design budgets

| ID | Task | Completion check | Status | Evidence / notes |
| --- | --- | --- | :---: | --- |
| 1.1 | Obtain and read the paper | Identify architecture, parameters and reported results | ✅ | Earlier review of Fig. 4, Figs. 7–9 and Tables I–II; detailed first-stage reasoning is still 4.1.1 |
| 1.2 | Select reference implementation | 180 nm implementation chosen | ✅ | Agreed; SMIC devices need characterization |
| 1.3 | Agree on scope | First stage and full schematic first, layout later | ✅ | Verification depth unresolved; the old schematic-only scope has been superseded |
| 1.4 | Define measurement conditions | Each target has a test definition, stimulus, load, band and corner | ❌ | Numerical targets recorded below; unresolved conditions must remain explicit |
| 1.5 | Allocate provisional stage budgets | Explain current, headroom, gain/noise/load/frequency budgets and revise after tests | ❌ | Do not require every individual stage to meet every whole-system specification |
| 1.6 | Clarify graduation deliverables | Deadline, supply-range interpretation and layout verification confirmed | ❌ | Deadline unannounced; questions do not block one-device learning |

### Assignment targets and open definitions

**Source: supervisor assignment; table and test-definition comments compiled by tutor.**

Source: D:/what_i_am_doing/Project/Graduation_Project/docx/3.西安电子科技大学本科毕业设计（论文）任务书_本人自用（需装订）-1 2.docx, read on 2026-11-12. Values below are targets, not achieved results.

| Quantity | Whole-amplifier requirement | Initial design choice / unresolved test definition |
| --- | --- | --- |
| Supply | 0.5–1 V | Start at 0.6 V; full-range specification coverage unknown |
| Bandwidth | 1–1.5 kHz | Confirm passband and corner definitions, especially the lowest signal frequency; distinct from chopping frequency |
| Input impedance | ≥100 MΩ | Define differential/common-mode stimulus, frequency band and chopped measurement method |
| Input-referred noise | ≤5 µV | Integration limits, RMS convention and filtering remain to confirm |
| Gain | Assignment ≥50 dB; user clarifies open-loop >50 dB | Define measurement frequency, differential input/output, DC controls and chopped/unchopped conditions; closed-loop gain still to choose |
| $\mathrm{PSRR}$ / $\mathrm{CMRR}$ | ≥90 dB / ≥85 dB | Define frequency, supply/input stimulus and measurement mode |
| $\mathrm{THD}$ | ≤0.5% | Define input frequency/amplitude, output swing convention, load and analysis window |
| Stability | Verify applicable signal and bias feedback loops | Engineering verification task; choose loop configurations and margins; standalone open-loop phase alone does not establish closed-loop stability |
| Output swing / load | No numerical requirement provided | Select and record provisional test conditions; do not invent supervisor requirements |
| Current / power | No numerical limit provided | Record total with bias/auxiliaries and clock-power accounting |

### How the student's existing design method applies

The two handwritten images under “The design steps I summarize by myself” in [[Analog IC]] connect power/current, swing/headroom, gain checks, channel length and fine-tuning. Those are useful relationships; the particular textbook branch allocations and square-law formulas are not universal design rules. The requested section of [[Paper reading]] contains DOI 10.1109/4.535411 as a reading reference; no further derivation was present there during this review.

Start with supply/signal constraints and provisional noise/bandwidth/loading budgets, characterize the devices, then iterate current and geometry against headroom, gain, noise and stability. If a hard power limit is later supplied, it bounds current as $I_{\max}=P_{\max}/V_{DD}$. Without one, the paper current is an exploratory starting point. Noise constrains useful $g_m$, but 5 µV alone cannot determine $g_m$ without its integration band, flicker/chopping and filtering conditions.

At a chosen bias, $g_m=(g_m/I_D)I_D$ and transistor intrinsic gain is $g_m/g_{ds}$. In weak inversion, $I_D\approx I_0\exp\!\left(V_{GS}/(nU_T)\right)$ and $g_m/I_D\approx 1/(nU_T)$ provide intuition; obtain actual SMIC curves. Use neither positive strong-inversion overdrive nor square-law sizing as the primary deep-subthreshold input-device method. Longer L may improve output resistance while changing capacitance, speed, area and leakage. Process constants $\mu C_{ox}$, $\lambda$, $\gamma$ and $V_{TH}$ from the student's earlier table are not all prerequisite hand-extracted constants: measured $g_m/I_D$, current density, $g_{ds}$, body sensitivity and capacitances at relevant biases are more useful here.

### Paper reference register — not assignment achievements

**Source: paper; usage comments written by tutor.**

| Parameter | Paper 180 nm reference | How we use it |
| --- | --- | --- |
| Input MP1/MN1 $W/L$ | $10\,\mu\mathrm{m}/0.4\,\mu\mathrm{m}$ | Initial characterization sample / benchmark |
| Tail MP2/MN2 $W/L$ | $10\,\mu\mathrm{m}/10\,\mu\mathrm{m}$ | Characterize independently; not proof of operating region |
| $C_g$ / $C_s$ | 3.5 pF / 20 pF | Initial coupling network; distinguish $C_s$ from transistor parasitic $C_{gs}$ |
| $C_{gf}$ / $C_{sf}$ | 35 fF / 200 fF | Feedback candidates; derive whole-network gain and parasitic sensitivity |
| $C_{i2}$ / $C_{i3}$ | 1.8 pF / 200 fF | Later-stage coupling starting values |
| Stage main currents | 24 nA / 7.2 nA / 4.8 nA | Provisional comparisons, not assigned final budgets |
| Bias current / $I_b$ | 4.2 nA total bias / 600 pA $I_b$ | Replica/current-accounting reference; not all missing circuit sizes are published |
| Nominal supply / chopping | 0.6 V / 12 kHz | Baseline supply; chopping remains a distinct design/test parameter |
| Full-amplifier results | 40 nA, 24 nW, 39 dB closed-loop gain, 1.6 kHz $\mathrm{BW}$ | Paper results, not our measurements; closed-loop 39 dB does not contradict the clarified open-loop target |
| Noise / impedance / rejection | 5.09 µV rms, about 100 nV/√Hz floor, >75 MΩ, $\mathrm{CMRR}$ >83 dB, $\mathrm{PSRR}$ >88 dB below 1 kHz | Assignment targets differ; compare only with matched measurement definitions |

## 2. Prepare and verify the environment

| ID | Task | Completion check | Status | Evidence / notes |
| --- | --- | --- | :---: | --- |
| 2.1 | Organize the centralized PDK | Keep the complete kit in the established location | ✅ | Previously checked through FileZilla; user handover. |
| 2.2 | Confirm project-local output in the practice project | Log shows output inside that project's simulation directory | ✅ | Previous log confirmed the path; this does not establish that all simulation errors were resolved. |
| 2.3 | Check available interface-control tools | Confirm whether the current VM desktop can be inspected | ✅ | Computer Use successfully inspected VMware and Virtuoso on 2026-10-21. FileZilla was detected, but its folder listing was not successfully inspected in this session. Recheck availability in future sessions. Rechecked 2026-11-17: the Computer Use backend is currently unavailable (its powershell.exe spawn fails because C:\Windows\System32\WindowsPowerShell\v1.0 is absent from both machine and user PATH). Tutoring proceeds with student-supplied screenshots until this is fixed. |
| 2.4 | Inspect previous model configuration and logs | Determine whether VACOMP-2096 recurs; diagnose if necessary | ✅ 2026-11-17 | `res.def` and `res_rf.def` errors remain unresolved in the handover. Do not delete these files. 2026-11-17 first Spectre run on tb_n18_char read both files and every model include with NO FATAL and no VACOMP-2096; only deprecation warning SPECTRE-17101 (checklimitdest=psf). Not reproduced in this project/config; root cause of the old practice-project failure still unknown - keep the files and this note. |
| 2.5 | Verify PDK suitability | Identify core MOS, capacitors, well options, model sections, and relevant limitations | ❌ | Partially complete: n18 and p18 symbols and CDF parameter fields inspected. Models at 0.6 V/nA, capacitor options, and well/pseudo-resistor suitability remain unverified. |

## 3. Create an independent reproduction project

| ID  | Task                                          | Completion check                                           | Status | Evidence / notes                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| --- | --------------------------------------------- | ---------------------------------------------------------- | :----: | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 3.1 | Create the new project directory              | Independent directory; practice project preserved          |   ✅    | VM terminal pwd confirmed /home/userhush/Projects/IC_Projects/CCIA. Practice-project directory was also visible in a listing; its contents were not audited.                                                                                                                                                                                                                                                                                                                                                                                            |
| 3.2 | Configure cds.lib and create a design library | Register centralized PDK and attach appropriate technology |   ✅    | Inspected cat cds.lib showing Cadence INCLUDE and centralized smic18mmrf DEFINE. Library Manager confirmed ccia_lib at `/home/userhush/Projects/IC_Projects/CCIA/ccia_lib`. CIW reported successful technology attachment; techGetTechFile(ddGetObj("ccia_lib"))~>libName returned "smic18mmrf". Backup command completed without a displayed error.                                                                                                                                                                                                    |
| 3.3 | Configure startup and simulation output       | New sessions use this project's own results directory      | ✅ | Do not copy the practice project's absolute output path. see [[Cadence virtuoso tutorial#move the simuilation folder to current working directory]] for specific procedure. Historical evidence found 2026-11-17: the tutorial screenshot `Pasted image 20261021141012.png` shows `.cdsinit` already written in the CCIA directory with `envSetVal("asimenv.startup" "projectDir" 'string "/home/userhush/Projects/IC_Projects/CCIA/simulation")`. Whether a new Virtuoso session loads it and ADE actually runs there is unverified; check live in S0. Live terminal check 2026-11-17: `cat .cdsinit` in the CCIA directory returns exactly this line and the student launches `virtuoso &` from that directory; no `simulation/` directory exists yet because no run has happened. ADE Setup → Simulator/Directory/Host live-verified 2026-11-17 (student screenshot): simulator spectre, Project Directory /home/userhush/Projects/IC_Projects/CCIA/simulation, host mode local. First netlist created 2026-11-17 at CCIA/simulation/tb_n18_char/spectre/schematic/netlist/input.scs (generated Nov 17 06:43:40 VM time); projectDir behavior verified end-to-end. 3.3 done. 2026-11-18 bridge audit: .cdsinit is a legal two-line SKILL continuation (106 bytes, sha256 f3624f2c51107c1b58788896e25c837730024108abce04e613335725041685ef); semantics unchanged; cds.lib sha256 ebe75baab32ba5c3f40e01fc2581d2ce1da3158214f65503c628fe2fe7618573. |
| 3.4 | Configure model files and process corner      | Netlist loads intended models without invalid includes     | ✅ | Record actual model paths and selected sections in S0; validate loading with S1 before integrating the first stage. Earlier student suggestion was to defer this to 4.3; an early one-device test isolates model problems more efficiently. 2026-11-17: ADE Model Library Setup shows PDK-provided GLOBAL model files auto-listed and enabled: SMIC_018_MMRF/models/spectre/ms018_v1p7_spe.lib sections tt/bjt_tt/res_tt/mim_tt, ms018_v1p7_res_spe.ckt, ms018_rf_v1p5_spe.lib tt/res_tt/mim_tt, rf018_m6_res_spe.lib res_tt, plus diff_ind/spri_ind/var .ckt files. Nominal candidate = tt at 27 C. Loading validation pending first run (S1); watch for VACOMP-2096 from the res entries. Netlist 2026-11-17 confirms include lines ms018_v1p7_spe.lib sections tt/bjt_tt/res_tt/mim_tt plus res/rf/ind/var files, matching the GUI list; nominal tt retained. Loading VALIDATED 2026-11-17 by the first Spectre run (S1): every include read, res.def/res_rf.def included, no FATAL; circuit inventory nodes=2, bsim3v3=1, vsource=2; dc sweep VGS 0->0.6 completed; max I(VDC_S:p)=97.83 uA at 0.6 V; element.info written. 3.4 done.                                                                                                                                                                                                                                                                                                             |
| 3.5 | Run a minimal transistor test                 | Valid DC and transient results; no fatal errors            |   ❌    | Use S1 for DC current and operating-point evidence, then a minimal transient test for full completion of 3.5. Check node voltages and currents, not just run completion. Do this before full-stage verification.                                                                                                                                                                                                                                                                                                                                        |

## 4. Build and verify the input-boosted first stage

> [!note] Student notes — own reasoning, preserved from latest shared revision
> To let the complete amplifier meet those standards:
>
> + $V_{DD}$ ： 0.5-1v
> + $\mathrm{BW}$ ：1KHz-1.5KHz
> + $Z_{in} \geq 100\,\mathrm{M}\Omega$
> + Equivalent Input Noise ($v_{n,\mathrm{in}}$) : ≤5μV
> + Small signal Open-loop gain ($A_v$): ≥50 dB
> + Power Supply Rejection Ratio ($\mathrm{PSRR}$): ≥90dB, Common-Mode Rejection Ratio ($\mathrm{CMRR}$): ≥85dB
> + Total Harmonic Distortion ($\mathrm{THD}$): ≤0.5%
> + Open-loop stability and closed-loop stability
>
> i split the whole task to small tasks
> So i should let the first stage of the amplifier meet those standards:
>
> + $V_{DD}$： 1v
> + $\mathrm{BW}$：unknown yet
> + $Z_{in} \geq 100\,\mathrm{M}\Omega$ (reference paper use Positive Feedback Loop to increase iput impetance)
> + Equivalent Input Noise ($v_{n,\mathrm{in}}$): unknown yet
> + Small signal Open-loop gain($A_v$):  unknown yet
> + Power Supply Rejection Ratio ($\mathrm{PSRR}$): ≥unknown yet, Common-Mode Rejection Ratio ($\mathrm{CMRR}$): unknown yet
> + Total Harmonic Distortion ($\mathrm{THD}$): unknown yet
> + Open-loop stability should be concerned
>
>
> so we got those conditions:
>
>   
> | Specification | Process Parameters |
> | --- | --- |
> | $V_{DD}$: 1 V | $\mu_{n} C_{ox}$: unknown |
> | $\mathrm{BW}$: unknown yet | $\mu_{p} C_{ox}$: unknown |
> | $Z_{in} \ge 100\,\mathrm{M}\Omega$ (reference paper uses Positive Feedback Loop to boost input impedance) | $\lambda_{n}$: unknown |
> | Equivalent Input Noise ($v_{n,\mathrm{in}}$): unknown yet | $\lambda_{p}$: unknown |
> | Small-signal Open-loop Gain ($A_v$): unknown yet | $\gamma$: unknown |
> | $\mathrm{PSRR}$: unknown yet | $V_{TH,n}$: unknown |
> | $\mathrm{CMRR}$: unknown yet | $V_{TH,p}$: unknown |
> | $\mathrm{THD}$: unknown yet |  |
> | Open-loop stability should be concerned |  |
> | No output swing, no power consumption |  |
>
> this is all the conditions i could find

> [!tip] Tutor comment — current interpretation
> The student's question was 
> how to split system specifications into first-stage tasks. 
> Start with a valid biased core and measured device behavior; 
> derive provisional stage budgets in 1.5. 
> The first stage's output impedance/load, 
> useful band around the chopping frequency, 
> noise and input impedance interact with the rest of the CCIA. 
> Do not impose the whole-amplifier 100 MΩ, 50 dB or 1.5 kHz directly on this standalone stage. 
> Keep its signal path and DC-control loops stable under their intended connections.
>
> The student's 1 V entry and allocation of the full input-impedance target to the first stage remain above as historical reasoning. The confirmed initial supply is 0.6 V; stage budgets still need derivation. “No output swing, no power consumption” is retained as the student wrote it; the assignment has no supplied numerical swing or power limit, rather than implying zero swing or zero consumption.

### 4.1 Theory and device characterization

| ID | Task | Procedure / completion check | Status | Notes |
| --- | --- | --- | :---: | --- |
| 4.1.1 | Study and annotate Fig. 4 | Explain input and tail devices, DC current path, gate/source coupling and replica/branch-control loop polarities | In progress | Explain signs using $v_{id}=V_{IP}-V_{IN}$ and $v_{od}=V_{OP}-V_{ON}$ |
| 4.1.2 | Characterize candidate MOS devices | Complete 4.1.2a–e and retain curves plus operating-point conditions | ❌ | Use data for current, geometry and headroom decisions |
| 4.1.2a | S0: build n18 testbench | Separate ccia_lib/tb_n18_char/schematic; n18 $W=10\,\mu\mathrm{m}$, $L=400\,\mathrm{nm}$, $m=1$; source/bulk=0; drain vdc=0.15 V; gate vdc uses literal ADE variable `VGS` (representing $V_{GS}$); both source negatives grounded. Check and Save; inspect models/output | ✅ | Zero-body-bias reference test, not the full branch; back up the main design first. 2026-11-17: cell built; n18 q-form shows model n18, L=400n, total width 10u, m=1; VDC_S vdc=150.00m, VDC_G vdc=VGS; source, bulk and both source negatives grounded per screenshot; ADE variable VGS=0.3 imported, T=27 C. Netlist verified 2026-11-17: NM0 (net1 net4 0 0) n18 w=(10u) l=400n m=(1)*(1); VDC_S dc=150.00m; VDC_G dc=VGS; parameters VGS=0.3; temp=27 tnom=27; save NM0:s/g/b/d, saveOptions save=allpub, element info what=inst. S0 complete; the sweep is S1. |
| 4.1.2b | S1: sweep and locate 12 nA | Record provisional 27 °C and an available nominal model corner; DC sweep $V_{GS}$ 0–0.6 V, step 2 mV, $V_{DS}$=0.15 V. Plot magnitude of $I_D$ on logarithmic axis; locate and refine crossing locally. Save $g_m/g_{ds}$/$g_{mb}$ at selected point | ✅ | Report $V_{GS}$,$V_{DS}$,$V_{SB}$,$I_D$,$g_m/I_D$,$g_m/g_{ds}$ and log. Document source-current sign. If no crossing/error, diagnose before changing $W/L$; region label alone is insufficient. 2026-11-17: first run clean (see 3.4); sweep executed 0->0.6 V step 2 mV; I(VDC_S:p) max 97.83 uA; post-sweep notice VGS reset to original value 0.3 is normal. CLOSED 2026-12-02: VGS*=187.0183 mV; OP Id=11.9948 nA, gm=349.356 nS, gds=5.46872 nS, gmb=112.066 nS, gm/Id=29.1255, gm/gds=63.8825 (36.1 dB), vth=446.625 m, vdsat=41.975 m, region=0, cgg=16.3491 fF. Markers: 78.103 mV/dec -> n=1.31, ceiling 29.5 S/A; full-sweep fit 77.764 mV/dec -> n=1.3057, ceiling 29.610 S/A. gm/ID chart from exported 301-point CSV by central difference: at x=0.48 nA gm/Id=29.141 S/A; cross-check at OP bias +0.053% (gm), +0.001% (Id). Deliverables in D:\what_i_am_doing\Project\Graduation_Project\data\ (id_sweep.csv, gmid_chart.csv, gmid_chart.png) and scripts\gmid_chart.py. |
| 4.1.2c | S2a: headroom sensitivity | Hold selected $V_{GS}$; sweep $V_{DS}$ initially 0.02–0.30 V. Examine current/$g_{ds}$ near 0.10,0.15,0.20 V | ✅ | Test values are exploratory, not established branch drops. DONE 2026-12-02: 51-point LOG-spaced VDS sweep 0.02-0.30 V at VGS=187.0183 mV (student chose log steps; ratio 1.055655 constant). gds(nS)/gm-gds(dB): 0.05 V 57.07/15.7; 0.10 V 10.46/30.5; 0.15 V 5.477/36.1; 0.20 V 4.102/38.6; 0.25 V 3.480/40.0; 0.30 V 3.220/40.7. Cross-check at 0.15 V: Id -0.001%, gds +0.146% vs OP. Knee soft: 82% of Id(0.15) at 42 mV (=vdsat), 95% at 82 mV, 98% at 113 mV. Effective Early V = Id/gds rises 2.19->3.57 V (0.15->0.25 V). Deliverables data/id_vs_vds.csv + data/headroom_gds.csv + scripts/headroom_analysis.py; state3_headroom saved. |
| 4.1.2d | S2b: body sensitivity | Compare source=0.15 V, bulk=0, drain=source+$V_{DS}$, gate=source+$V_{GS}$ with the zero-$V_{SB}$ test; refine $V_{GS}$ for 12 nA | ✅ | Preserve $V_{GS}$/$V_{DS}$ when comparing; report actual absolute node voltages. 2026-12-04 measured (VSB=0.15): VGS*(12nA)=232.5447 mV (marker) / 232.7742 mV (CSV log-interp); shift=45.53-45.76 mV; I at old bias 187.0183 mV = 3.0743 nA (marker) / 3.0653 nA (CSV). shift/150mV=0.3035-0.3050 = AVERAGE of (n-1) over the swing, vs 0.3208 at VSB=0; sqrt(phi+VSB) model with phi=0.8 predicts 0.3070 (within 0.7%). n(VSB=0.15)=1.2828 (76.398 mV/dec) vs n(0)=1.31; n from current ratio 1.2935-1.2966. H2 confirmed with n(VBS) refinement. state4_body saved; id_vs_vgs_vsb015.csv exported (51 log-spaced points). |
| 4.1.2e | S2c: PMOS and tail devices | p18 source/bulk=0.6 V, drain=source−$V_{SD}$, gate=source−$V_{SG}$; sweep positive $V_{SG}$ using current magnitude. Then characterize $10\,\mu\mathrm{m}/10\,\mu\mathrm{m}$ tails and relevant body biases separately | ✅ | Record actual device/well constraints, corner and temperature; use several manageable batches. 2026-12-08 p18 half DONE: tb_p18_char bench S=B=0.6 (VDC_B=0.6-VSB, VSB=0 -> body-sweepable later), D=0.6-VSD, G=0.6-VSG; p18 symbol mirrors n18 (SOURCE=top pin) which caused a swapped-wiring trap fixed by swapping source roles in properties; open-editor shadows DB writes lesson. Measured (3001 pts, 200u step): WI 78.419 mV/dec, n=1.3167, ceiling 29.362 S/A; VSG*(12nA)=252.1388 mV (marker 252.1387); local gm/ID=28.341 S/A, gm=340.096 nS; |I| at VSG=187.0183mV = 1.8339 nA -> PMOS needs +65.12 mV gate drive vs NMOS at equal 12 nA. data/id_vs_vsg_p18.csv + scripts/p18_analysis.py. 2026-12-09 E2 tail n18 (W/L=1, L=10u) DONE: VGS*(12nA)=259.7415 mV, 24nA=285.5831 mV; WI(100-200mV) n=1.3062 ceiling 29.599 S/A; at its bias x=12nA gm/ID=27.245 S/A, gm=326.942 nS (moderate inversion, 25x input density); same-density gm/ID vs input within ~2%; data/data_table/{id_vs_vgs_tail,gmid_chart_tail}.csv + data/charts/gmid_chart_tail.png + scripts/gmid_chart_tail.py. 2026-12-09 E3 top p18 (W/L=1, L=10u) DONE: tb_p18_tail_char, PM0 l=10u w=10u, VSD=0.15 VSB=0 (designParamVals verified), 3001 pts 200u step, |Id| via i/PM0/S; VSG*(12nA)=335.3685 mV, 24nA=362.8163 mV; WI(80-160mV) n=1.2539 ceiling 30.834 S/A (plateau max 30.884); at bias x=12nA gm/ID=25.8114 S/A, gm=309.736 nS; same-density vs p18 input within ~3% (x=12: 25.811 vs 24.967), same-density VSG offset ~-37 mV => long-L lowers |VTH|; data/data_table/{id_vs_vgs_p18_tail,gmid_chart_p18_tail}.csv + data/charts/gmid_chart_p18_tail.png + scripts/gmid_chart_p18_tail.py. All four characterization curves (n18/p18 input + n18/p18 tail) complete; branch current = 12 nA (series 4-stack), 24 nA = total stage current (reference). Next: section 4.2 bias network / full-stage OP and AC. |

### 4.2 Build and size the core, bias and coupling network

#### 4.2.3 Main-stage dimensions and current/headroom budget

> [!note] Student notes — original question and earlier conclusion
> problem:
>
>
> As for the main part of the amplifier
> Can i directly apply the size of the transistor in paper ,
> or whether I should determine the size all by myself?
>   
> Earlier student answer (retained for context):
> CAN NOT

> [!tip] Tutor comment — correction recorded 2026-11-16
> Published dimensions CAN be a benchmark or initial candidate. Final dimensions must be justified and verified in SMIC; using a starting value does not prevent independent design. Preserve existing placements and compare evidence before resizing.

> [!note] Student decision — adjusted 2026-11-16
> temporary decision(adjusted 2026-11-16)
> start from paper dimensions

| ID | Task | Completion check | Status | Evidence / next action |
| --- | --- | --- | :---: | --- |
| 4.2.3 | Build and size first-stage core | Correct connectivity and a controlled-bias DC point with justified dimensions | ❌ | Parent task; use 4.1.2 characterization and 4.4 DC verification |
| 4.2.3a | Create first-stage schematic view | Correct library/cell/view opens | ✅ | Previously inspected ccia_lib/input_boosted_stage1/schematic; current saved contents need reconciliation |
| 4.2.3b | Place eight core MOSFETs | Names, models, dimensions and arrangement checked | ✅ | MP2P/MP1P/MN1P/MN2P left; MP2N/MP1N/MN1N/MN2N right; p18/n18, $W=10\,\mu\mathrm{m}$, input $L=400\,\mathrm{nm}$, tail $L=10\,\mu\mathrm{m}$, $m=1$; right mirrored. Placement evidence, not final sizing |
| 4.2.3c | Audit branch wiring and labels | $V_{DD}$/$V_{SS}$,$V_{ON}$/$V_{OP}$ and source-node labels electrically checked | ✅ | 2026-12-10 netlist read: left branch VDD→MP2P→MP1P→MN1P→MN2P→VSS, right mirrored; MP1/MN1 drains = VON/VOP; input gates net26/net16, tails net20/net8. Consistent with drawing. |
| 4.2.3d | Derive branch-current budget | Explain $24\,\mathrm{nA}/2=12\,\mathrm{nA}$ per series branch and $12\,\mathrm{nA}/600\,\mathrm{pA}=20$ | ✅ | S3-A measured supply 23.976 nA ⇒ 11.988 nA per series branch; 12 nA / 600 pA = 20 replica ratio; core power 0.6 V × 24 nA = 14.4 nW (excludes bias and clock). |
| 4.2.3e | Derive voltage budget | $0.6\,\mathrm{V}=V_{SD,p2}+V_{SD,p1}+V_{DS,n1}+V_{DS,n2}$; check against measured device curves | ✅ | S3-A measured split: MP2 0.1374 + MP1 0.0262 + MN1 0.2854 + MN2 0.1510 = 0.6000 V; VOP=VON=0.4364. MP1 triode (VSD 26 mV) is the CM-free settle point, not a wiring error; all-sat at CM=0.3 V is S4. |
| 4.2.3f | Select and justify geometry/current | Show model-based operating points, $g_m/g_{ds}$, noise and frequency tradeoffs | ❌ | Keep a parameter/assumption record; do not label chosen sizes as paper data |

#### 4.2.4 Bias, pseudo-resistors and capacitors

| Student doubt (tutor paraphrase) | Working answer | Experiment / decision needed |
| --- | --- | --- |
| Must all bias-circuit dimensions be chosen before any main-stage test? | Use explicitly documented ideal bias/reference sources or temporary DC control to isolate the core first; realistic bias remains a required later test | Replica and separate branch-control DC points, polarity, range, startup and settling |
| How to size unpublished replica devices? | Comparable bias and current scaling provide an initial $W/L$ estimate near 1/20 of corresponding main $W/L$ for 600 pA versus 12 nA; not a unique size | Check $V_{DS}$/$V_{SB}$, geometry effects, matching, current accuracy and headroom; ACMB sizing needs its own current/gain/stability analysis |
| How to select pseudo-resistors? | Choose low-frequency attenuation and recovery requirements first; then topology, I–V and differential resistance | For isolated gate path $f_L\approx 1/(2\pi R_b C_g)$; 3.5 pF and chosen 1 Hz give ~45.5 GΩ and $R_b C_g\approx0.159\,\mathrm{s}$, illustrative only. Test leakage/noise/nonlinearity/temperature/settling |
| Is 1–1.5 kHz the chopping frequency? | It is the assignment bandwidth; paper chopping is 12 kHz | Core must pass the modulated signal band; source-coupling response differs from the simple gate RC |
| Must $C_g$/$C_s$/$C_{gf}$/$C_{sf}$ be derived from scratch? | Start with registered paper candidates, understand the network, and sweep as needed | Derive capacitive feedback ratios and finite-loop-gain/loading/parasitic effects; distinguish $C_s$ from $C_{gs}$ |

Student's earlier external discussion link is retained as an optional reference, not reviewed evidence: https://chat.deepseek.com/share/0ma0pkpgnqsqtoceyu

| ID | Task | Completion check | Status | Evidence / notes |
| --- | --- | --- | :---: | --- |
| 4.2.4 | Design and verify the missing bias and pseudo-resistor circuits | Document topology, sizing rationale and successful circuit tests | ❌ | Parent task: complete 4.2.4a–f and realistic-bias verification in 4.8. |
| 4.2.4a | Determine the resistance of pseudo-resistors and determine the size of MOSFET in pseudo-resistors | Characterized I–V, differential resistance, recovery and noise | ❌ | Select low-frequency/recovery requirements first; see 4.2.4 design guidance. |
| 4.2.4b | Determine the biasing current and voltage, and determine the size of the biasing circuit | Valid replica and control-loop DC points, current, headroom and settling | ❌ | Use device characterization and current ratios; unpublished $W/L$ values are our design choices. |
| 4.2.4c | Add coupling, bias elements, body wiring, and pins | Complete and check Fig. 4(a) connectivity | ❌ | Four $C_g$ and four $C_s$ plus input/output pins visually checked; see 4.2.4d. Gate-bias elements, body wiring, supply interfaces and electrical audit remain pending. Document all ideal substitutions. |
| 4.2.4d | Place and wire the coupling network and signal pins | Visually trace $V_{IP}$/$V_{IN}$, $C_g$/$C_s$, and $V_{ON}$/$V_{OP}$ | ✅ | Screenshot reviewed 2026-10-24: $V_{IP}$ to left gates/right sources; $V_{IN}$ to right gates/left sources; $C_g$ 3.5pF, $C_s$ 20pF. Historical screenshot evidence only. Later live inspection showed apparently open capacitor terminals; reconcile current saved wiring in 4.2.4e. Pin directions and netlist verification remain pending. |
| 4.2.4e | Audit connectivity and supply interfaces | Highlight $V_{IP}$/$V_{IN}$/$V_{ON}$/$V_{OP}$; verify crossings, pin directions and actual supply net names | ✅ | Supply symbols are present; decide explicit supply pins for reusable cells. Labels alone do not supply voltage. 2026-11-17 full-view screenshot: CS1-CS4 appear wired to source nodes; CG1-CG4 transistor-side terminals appear OPEN (gap to gate pins) and gate/bulk pins carry floating-pin markers - 2026-11-17 Check and Save: 0 errors, 12 warnings (G on MN2N/MN2P/MP2N/MP2P; B on all eight). 2026-11-18 bridge read-only audit: CG1-CG4 MINUS wired to input-pair gates (H1 open-CG REFUTED); floating G = the four tail devices, bias pending (S3/S4); eight bulks float on single-member nets -> S2 tie NMOS B to vss!, PMOS B to vdd!; input-pair gates cap-only, DC-bias intent to verify vs paper. Supply nets are global vdd!/vss! via analogLib.vdd/vss (I6/I7); pins VIP/VIN/VON/VOP present. Backup exists at CCIA/backups/input_boosted_stage1_2026-11-17. 2026-12-02 S2 bulk repair DONE, verified three ways: pre-S2 backup backups/input_boosted_stage1_pre-S2_2026-12-02; CIW log /home/userhush/CDS.log lines 678-683 = 0 errors, 4 warnings (G on MN2N/MN2P/MP2N/MP2P only); bridge read-only DB audit: all four n18 B=vss!, all four p18 B=vdd!, vss! and vdd! each 7 instTerms, floating set exactly MN2N.G=net8, MN2P.G=net13, MP2N.G=net20, MP2P.G=net23. Remaining S2: 4.1.2c headroom sweep, then p18 and long-tail characterization. |
| 4.2.4f | Complete MOS body connections | Record each body net and confirm PDK well/device restrictions | ❌ | Do not tie each body to its source without checking paper body-effect assumptions and available devices. |

### 4.3 Verify and iterate from the observed cause
| ID | Task | Completion check | Status | Evidence / notes |
| --- | --- | --- | :---: | --- |
| 4.4 | Verify DC operating point | Check branch currents, device voltages, and output headroom | ❌ | S3-A 2026-12-11: supply 23.976 nA (branch 11.988 nA); MN1/MN2/MP2 saturated, MP1 triode; VOP=VON=0.4364. Target CM 0.3 V + all four saturated is S4 (replica/CM bias). |
| 4.5 | Test gate and source coupling separately | Verify gain, polarity, and useful frequency ranges | ❌ | Maintain consistent loading and bias. |
| 4.6 | Test both coupling paths together | Demonstrate input boosting under matched conditions | ❌ | Compare with separate-path results. |
| 4.7 | Compare with a conventional inverter-based reference | Compare gain and input-referred noise at consistent current and loading | ❌ | State noise bandwidth and normalization. |
| 4.8 | Implement the bias circuits | Replace temporary bias sources and verify bias-loop operation | ❌ | Include startup and settling checks. |
| 4.9 | Check first-stage robustness | Repeat essential checks over selected corners and temperatures | ❌ | Select and document test coverage. |

Before AC, verify both branch currents, all device terminal voltages and outputs. Fixed biases can rail high-gain outputs; temporary DC control may be needed and must be documented. For path comparisons retain bias and loading; disable a drive by AC-grounding it without deleting its coupling capacitor. Later replace ideal bias/resistor elements, repeat boosting and check startup, settling and leakage/tolerance sensitivity.

## 5. Build the complete amplifier

Refine numerical budgets with first-stage results. These rows provide an integration outline; they do not imply final later-stage sizes are known.

| ID | Task | Completion check / dependency | Status | Notes |
| --- | --- | --- | :---: | --- |
| 5.1 | Design and verify stage 2 | Current/headroom and bias-loop DC, gain/phase, load and startup verified | ❌ | Fig. 8; characterize missing dimensions; paper main current 7.2 nA is a candidate |
| 5.2 | Design and verify stage 3 | Bias, CM control, gain, load, swing and settling verified | ❌ | Fig. 9; paper main current 4.8 nA is a candidate |
| 5.3 | Verify interstage coupling and pseudo-resistors | Correct independent DC levels and useful frequency response | ❌ | $C_{i2}$/$C_{i3}$ candidates from reference register; verify leakage/recovery |
| 5.4 | Integrate capacitive feedback | Valid full DC state and chosen closed-loop response without chopping first | ❌ | Derive network gain; closed-loop target distinct from >50 dB open-loop target |
| 5.5 | Verify signal and bias-loop stability | Define loop configurations, loading and stability/settling criteria | ❌ | Recheck after chopping and positive feedback; preserve DC controls in suitable tests |
| 5.6 | Add chopping and clocks | Verify modulation/demodulation, recovered signal, noise/ripple and power boundary | ❌ | 12 kHz paper starting candidate; record levels,duty,nonoverlap and switch implementation |
| 5.7 | Add input-impedance enhancement | Disabled/enabled impedance and stable response compared | ❌ | Full-system ≥100 MΩ is the target; positive feedback needs stability checks |

## 6. Evaluate and document performance

Measure during development as well as final evaluation. Define conditions through 1.4 and use appropriate periodic or validated transient methods when chopping is active. Ordinary unchopped AC/noise tests are intermediate evidence only.

| ID | Measurement | Completion evidence | Status |
| --- | --- | --- | :---: |
| 6.1 | Open-loop gain; closed-loop gain and bandwidth | >50 dB open-loop under defined conditions; separately chosen closed-loop gain and 1–1.5 kHz $\mathrm{BW}$; record differential definitions and bias controls | ❌ |
| 6.2 | Total current and power | Include implemented stages,bias/auxiliaries and explicitly account for clocks; compare to paper with matching boundaries | ❌ |
| 6.3 | Input-referred noise | ≤5 µV under agreed integration/filter/RMS conditions; distinguish noise density from integrated noise | ❌ |
| 6.4 | NEF/PEF comparison | Consistent current,temperature,bandwidth and noise definitions if useful for paper comparison | ❌ |
| 6.5 | Input impedance, $\mathrm{PSRR}$ and $\mathrm{CMRR}$ | ≥100 MΩ, ≥90 dB $\mathrm{PSRR}$, ≥85 dB $\mathrm{CMRR}$ with defined frequency/stimulus/mode | ❌ |
| 6.6 | $\mathrm{THD}$ and output swing | ≤0.5% $\mathrm{THD}$ with defined frequency,amplitude,load,output convention and window | ❌ |
| 6.7 | Robustness | Document supply/corner/temperature and mismatch coverage where models exist; no unsupported full-range claim | ❌ |
| 6.8 | Thesis and reproduction report | Assignment targets versus own results and paper; calculations,design choices,paths and limitations recorded | ❌ |

## 7. Layout and physical verification — later phase

| ID | Task | Completion check | Status | Scope limitation |
| --- | --- | --- | :---: | --- |
| 7.1 | Clarify physical deliverables and tools | Supervisor expectations and PDK/Calibre decks/extraction availability recorded | ❌ | Required verification depth unknown |
| 7.2 | Plan and draw layout | Schematic mature; matching,well/body,capacitor,clock routing and parasitic constraints addressed | ❌ | Layout is stated in assignment |
| 7.3 | DRC/LVS | Required checks and results documented | ❌ | Proposed verification work; final graduation scope to confirm |
| 7.4 | Extract and re-simulate | Compare relevant metrics before/after parasitics and resolve regressions | ❌ | Proposed post-layout phase; scope/tools to confirm |

## Immediate next session

**S3-A closed 2026-12-11; S4 is next.** Read this file plus `CCIA_TUTOR_HANDOFF_2026-12-11.md` section 7; do not restart. S4 = 4.2.4a/b/c (+f): replace the four ideal gate sources with a replica bias (600 pA, 1:20 scaled devices) and pseudo-resistor gate DC paths; pin the output CM to 0.3 V with all four devices saturated; then AC gain/GBW and noise. Batch order:

- **B0** back up the cellview to `CCIA/backups/input_boosted_stage1_pre-S4_<date>` and save an ADE state.
- **B1** temporary 1 GΩ CM pin from VOP/VON to a 0.3 V source; sweep VBP1 (0.15–0.19 V) to move MP1 out of triode; read the all-sat OP (per-device gm/gds, CM-pin current).
- **B2** replica bias: 600 pA reference, W/20 same-L tails for VBN2/VBP2, and input-gate bias loops; topology to be checked against Fig. 4(b) before building.
- **B3** pseudo-resistors: Rb = 1/(2π f_L Cg); f_L = 100 Hz and Cg = 3.5 pF give Rb ≈ 455 MΩ (the 2026-12-11 handoff prints 455 GΩ: 1000x typo); f_L = 1 Hz gives 45.5 GΩ. DC path from each input gate to its replica-derived bias.
- **B4** remove the ideal sources; re-verify 12 nA, CM 0.3 V, all saturated; then AC gain/GBW and noise.

Keep every temporary element labelled and every ideal substitution documented in the log.
## Environment reference

The following paths and versions come from the user's handover and should be inspected when precise diagnosis is required.

```text
Linux user: userhush
VM: CentOS 7 on VMware
SFTP host: 192.168.30.100
Virtuoso: IC618
Spectre: 18.1.0.077

Cadence installation:
/home/userhush/Program/eda/cadence/IC618
/home/userhush/Program/eda/cadence/SPECTRE181

Central PDK kit:
/home/userhush/Program/eda/cadence/pdks/pdks_after_extraction/SMIC_018_MMRF

PDK device library:
/home/userhush/Program/eda/cadence/pdks/pdks_after_extraction/SMIC_018_MMRF/smic18mmrf

New reproduction project:

/home/userhush/Projects/IC_Projects/CCIA

Design library: ccia_lib (attached to smic18mmrf)

Cell/view: input_boosted_stage1/schematic

Configuration backup: cds.lib.before_library_creation



Existing practice project — preserve:
/home/userhush/Projects/IC_Projects/Analog_IC_learning_project_2
```

## Open questions and unresolved issues

| Question / issue | Current state | Action |
| --- | --- | --- |
| Deadline / supply-range / physical verification | Deadline unannounced; range interpretation and layout depth unknown | Clarify when available; continue S0–S1 now |
| Measurement definitions | See 1.4 and assignment table | Agree bands,stimuli,loads and modes before claiming compliance |
| Current saved schematic | Historical visual evidence conflicts with later apparent open terminals | Audit 4.2.4e; preserve prior evidence and backup |
| Model/output/startup | Unverified for new project; practice project's cds.lib/.cdsinit not reread in this session | Verify 3.3–3.5; never copy its absolute simulation path unchanged |
| VACOMP-2096 | Earlier res.def/res_rf.def issue has no confirmed root cause/fix; previous transient success does not prove permanent resolution | If it recurs, inspect netlist/includes/log; do not delete those PDK files. 2026-11-17: did NOT recur in the CCIA tb_n18_char first run (all includes read, no FATAL); risk downgraded but not closed - old practice-project root cause unknown. |
| Earlier practice-project plots | Port currents were seen; full input/output voltage verification was not documented | Do not count as reproduction performance evidence |
| PDK differences and missing sizes | Same node is insufficient; auxiliary details may be unpublished | Characterize devices and label chosen implementation/ideal elements explicitly |

## Progress log

| Date | Update | Evidence / author |
| --- | --- | --- |
| 2026-10-20 | Created the shared plan from the agreed scope and existing conversation. No new circuit tasks marked complete. | Assistant; environment completion based on user handover. |

| 2026-10-21 | Reviewed user notes: marked 3.1 complete as user-reported; retained 3.2 as incomplete with partial progress recorded. Updated project path and flexible-order guidance. | Assistant reviewed this Markdown file; no direct VM verification. |


| 2026-10-21 | End-of-session update: verified Computer Use, project/library setup and technology attachment; created first-stage schematic and placed eight sized MOSFETs. User reports saving. Wiring is not yet verified; resume from saved schematic inspection. | Assistant checked live VM screens and user-supplied screenshot; no simulation results. |


| 2026-10-24 | Visually reviewed core rails, outputs, eight coupling capacitors and input routing. Confirmed 0.6V and Table I design basis; added calculation, device characterization, bias sizing, pseudo-resistor design and staged integration work packages. Electrical audit and simulation remain pending. | Assistant: supplied schematic screenshot and paper pages 5/7 reviewed; no simulation evidence. |

| 2026-11-12 | Read DOCX assignment and reviewed student's design questions; clarified system-versus-stage targets and missing measurement definitions. | Planning only; no new circuit performance evidence. |
| 2026-11-16 | Integrated decisions and S0–S5 session schedule into main task tables; confirmed 0.6 V/0 V and user open-loop >50 dB target; corrected obsolete 1 V/3 V assumptions and retained existing IDs/evidence. | Backed up latest plan before editing; no new circuit inspection or simulation. |

| 2026-11-17 | Tutor formatted student notes and separate tutor comments; added authorship convention and LaTeX notation; preserved historical student reasoning and task statuses. | Formatting only; compared with saved tutor revision; no new simulation evidence. |
| 2026-11-17 | Session resumed from handoff: plan SHA256 verified identical to the handoff snapshot (no student edits since); S0 remains the next session. Host workspace file permission repaired with student approval (rollback kept in Graduation_Project\acl-recovery). Desktop inspection unavailable this session; PATH cause recorded in 2.3. Historical 2026-10-21 .cdsinit evidence added to 3.3; live verification still pending. S0 batch issued; awaiting student evidence. | Tutor: hash check, tool re-discovery and tutorial screenshot review; no VM or simulation evidence. |
| 2026-11-17 | S0 evidence E1 received (student terminal screenshot + answers): CCIA contains ccia_lib, cds.lib, cds.lib.before_library_creation and two logs; cat .cdsinit matches the tutorial line; launch is virtuoso & from the CCIA directory; ADE L always; nothing changed since handoff; no test cell exists yet; simulation/ not created. Extra directory I_will_name_it_later noted and preserved. Full S0 batch re-issued with ADE L specifics. | Student screenshot and answers; tutor interpretation; no simulation evidence. |
| 2026-11-17 | S0 evidence E2-E6 received and reviewed: backup created; tb_n18_char built with correct properties and grounding; ADE L projectDir = CCIA/simulation, spectre, local; T=27 C; PDK global model list enabled (tt nominal candidate). E7 missing: netlist never created (Simulation-Netlist submenu not executed) and cat used the literal placeholder, so find returned empty. Main-schematic full view suggests open CG transistor-side terminals (H1, pending check messages). VM clock reads Mon 21:30 while host is Tue 2026-11-17: VM date offset noted, fix later. Completion batch issued. | Student screenshots 1-8 and terminal text; tutor interpretation; no simulation evidence. |
| 2026-11-17 | S0 CLOSED. C1: main Check and Save = 0 errors / 12 warnings (G floating on MN2N/MN2P/MP2N/MP2P; B floating on all eight), confirming H1; CG caps open transistor-side, CS caps wired. C2: variable name VGS confirmed; netlist created via Simulation-Netlist-Create. C3: input.scs at CCIA/simulation/tb_n18_char/spectre/schematic/netlist/; includes tt/bjt_tt/res_tt/mim_tt + rf/res/ind/var; NM0 (net1 net4 0 0) n18 w=10u l=400n; VDC_S dc=150m, VDC_G dc=VGS; parameters VGS=0.3; temp=27; save NM0:s/g/b/d, save=allpub, element info what=inst. S1 sweep batch issued; the first run validates model loading. | Student CIW text, two screenshots, terminal paste; tutor interpretation; still no simulation run. |
| 2026-11-17 | S1 first Spectre run CLEAN: models loaded (res.def/res_rf.def read, no VACOMP-2096), inventory 2 nodes / 1 bsim3v3 / 2 vsource, dc VGS 0->0.6 V step 2 mV completed in about 2 s, max I(VDC_S:p)=97.83 uA at 0.6 V, element.info written; only SPECTRE-17101 deprecation warning; post-sweep VGS reset notice normal. VM load average 99 percent noted (other activity), run unaffected. 2.4 and 3.4 marked done; 4.1.2b in progress. Remaining S1: log curve, 12 nA crossing, single-point OP table. | Student spectre.out paste; tutor interpretation; first validated simulation of the reproduction project. |
| 2026-11-19 | Student paused Virtuoso operations at S1 step 4 (linear-axis curve seen; 12 nA crossing and OP table pending) to learn the gm/ID principle with a separate theory agent. Operations-state handoff for that agent written to D:\Documents\ChatGPT\Linux learning (using CentOS 7)\CCIA_GMID_THEORY_HANDOFF.md (project snapshot, resume point, teaching objectives, hard boundaries, completion protocol). Student baseline = Razavi strong-inversion hand calculation; own design-step summaries at Analog IC.md:952 and Analog IC.md:1045 (image-only notes). Theory agent must not operate Virtuoso/bridge/Spectre and must not edit this plan. | Student pause decision (m00214); tutor handoff authoring; no new simulation evidence. |
| 2026-11-28 | Student returned from the completed gm/ID theory session (handoff status 2026-11-20; GMID_THEORY_NOTES.md read by tutor). S1 resumed at step 4. Tutor answered the CSV question: no export/import needed for steps 4-6; gm/ID = d(ln I_D)/dVGS is computable inside ViVA from the saved sweep; CSV export (VM to Windows) is optional later for the chart family and thesis figures. Step-4 batch issued: log axis, decade markers for n, 12 nA crossing. | Student return message (m00241); theory handoff section 9 and notes read; no new simulation evidence yet. |
| 2026-11-29 | S1 step 4 in progress: student loaded saved ADE state1 (Directory option, ~/.artist_states, ccia_lib/tb_n18_char/spectre) and completed R2/R3 (log-axis dc plot of i/NM0/D, dataset dc-dc, X 0-0.45 V). Tutor read from screenshot: ~70 mV/decade (n about 1.17, WI ceiling about 33 S/A) and 12 nA crossing about 0.18 V; theory-note placeholders superseded once markers confirm. Student challenged necessity of the n/ceiling read; tutor verdict: the gm/ID chart from OP gm (exact BSIM derivative) or central difference is the sizing deliverable (student correct); n/ceiling retained as independent cross-check, WI-to-MI boundary locator and thesis characterization number, NOT a sizing input; R5 crossing mandatory because it sets the step-5 bias. Combined batch R4+R5+step 5 issued (decade markers, 12 nA marker, single-point run, full OP table). | Student screenshots (state-load dialog, log plot) and question m00261; tutor interpretation; no new simulation yet. |
| 2026-12-01 | S1 OP obtained: student re-ticked Save DC Operating Point (state1 had saved it nil), re-ran 3-point micro-sweep 185.0183-189.0183 mV step 2 m, Print-DC Operating Points now live; state re-saved. Measured at VGS=187.0183 mV: i1=11.9948 nA (0.043% below 12 nA -> step-6 refine WAIVED), gm=349.356 nS, gmoverid=29.1255 S/A, gds=5.46872 nS (gm/gds=63.88 = 36.1 dB intrinsic gain), gmb=112.066 nS (gmb/gm=0.3208 -> n=1.321, agrees with log-slope n=1.310), fug=3.4009 MHz, ft=NaN (ignore). Cross-checks: gmoverid vs local log-slope 29.16 (0.12%) and WI ceiling 29.5 (1.2%) PASS. Remaining: worksheet rows vgs/vds/vbs/vth/vdsat/region/cgg; full 0-0.6 V 2 mV sweep re-run WITH OP save to restore curve and per-point gm for the gm/ID chart. | Student dc-form and OP-window screenshots m00408-m00414; tutor computation; first measured gm/ID of the project. |
| 2026-12-02 | S1 worksheet complete at VGS=187.0183 mV: vgs=187.018m, vds=150m, vbs=0, vth=446.625m (vgt=-259.607m -> deep WI), vdsat=41.975m (vsat_marg=108.025m -> saturated wrt VDS), region=0 (BSIM3 cutoff/WI flag), cgg=16.3491f (fug=gm/(2 pi cgg)=3.4009 MHz confirmed), self_gain=63.8825=gm/gds, rout=182.858M=1/gds, ron=12.5054M=vds/id, vearly=2.1934 V. Full 0-0.6 V 2 mV sweep re-run WITH Save DC OP; curve restored; state saved as state2_0_600_log_plot. SSH read-only: psf now has dc.dc 46076 B + dcOp.dc 2628 B + dcOpInfo.info; OP names live in dcOpInfo.info, per-point OP NOT stored as sweep traces in dc.dc -> gm/ID chart will be built from central difference on an exported 301-point Id CSV (notes section 8.2, 0.05% WI error), cross-checked against OP gm=349.356 nS at 187 mV. Batch: ViVA File-Export CSV of i/NM0/D, SFTP to Windows workspace data dir. | Student OP-window screenshots m00422-m00428 and restored log plot; tutor SSH verification; no design edits. |
| 2026-12-02 | S2 bulk repair verified three ways (CIW 0 errors/4 tail-G warnings; bridge SKILL audit 4x n18 B=vss!, 4x p18 B=vdd!; backup pre-S2 present). S2a headroom sweep completed after two GUI lessons: OSSHNL-109 (unsaved schematic blocks netlisting) and body-click=save vs pin-click=plot selection grammars; failed run also deletes psf (export-before-rerun habit). CDS.log explained as CIW session transcript in $HOME, independent of asimenv projectDir (verified /proc/3258/cwd = CCIA). Headroom numbers recorded in 4.1.2c. Next: 4.1.2d body sensitivity. | Student screenshots m00542-m00588; tutor SSH/scp verification and scripts/headroom_analysis.py computation. |
| 2026-12-02 | S1 CLOSED. Student exported 301-point Id sweep via ViVA Export Waveforms (CSV; File menu has no Export in this build - right-click/Tools route); tutor fetched over key-based SSH to Graduation_Project\data\id_sweep.csv and computed central-difference gm/ID chart (scripts\gmid_chart.py, data\gmid_chart.png/csv). Cross-checks at VGS=187.0183 mV: Id +0.001%, gm +0.053%, gm/Id +0.053% vs printed OP - matches notes section 8.2 predicted 0.05% WI error. Chart read at paper bias x=0.48 nA: gm/Id=29.141 S/A, Id=12.005 nA, VGS=187.033 mV. Lesson: compare central-difference gm at the SAME bias as OP (log-space interpolation); naive nearest-grid compare showed a fake -2.8% error. Schedule S1 done, S2 next. | Student export dialog screenshot and saved CSV; tutor computation; no design edits. |
| 2026-12-02 | S2 bulk repair executed by student (8 B pins to vss!/vdd! symbols) and verified by tutor: SSH read of /home/userhush/CDS.log (CIW log lives in HOME, not the project dir) shows 0 errors / 4 warnings; bridge read-only SKILL audit (scripts/s2_bulk_audit.py) confirms bulk nets and the exact 4-pin floating set; pre-S2 backup present. Lesson: SKILL loop variable must not be named t (protected). 4.2.4e closed; S2 continues with 4.1.2c headroom sweep. | Student Check-and-Save; tutor SSH + bridge read-only verification; first design edit of the project, backed up. |
| 2026-11-30 | Step-5 OP print blocked: Results-Print submenu entirely gray although Direct Plot-DC works. Read-only SSH forensics: netlist has dc start=187.0183m stop=187.0184m step=0.1m oppoint=rawfile and parameters VGS=187.0183m; psf/dc.dc (3032 B) strings contain ONLY NM0:d/g/s/b, net1, net4, VDC_G:p, VDC_S:p - no gm/gds/vth/region at strings -n 2 - so OP parameters were NOT emitted into the rawfile despite oppoint=rawfile; Select Results-Update Results did not help; no psfascii binary in SPECTRE181/bin and bridge PSF parser is ASCII-only. Tutor pivot: obtain gm at the 12 nA bias by central difference on a 3-point micro-sweep 185.0183m/187.0183m/189.0183m (step 2m) using saved terminal current NM0:d (notes GMID_THEORY_NOTES.md section 8.2, error about 0.05 percent in WI); OP-only worksheet fields (vth, vdsat, region, gmb, cgg) to be retried on the full-sweep re-run with Save DC Operating Point, else inferred physically and labelled as such. | Student gray-menu reports m00357/m00373 and Select Results screenshot m00368; tutor SSH strings/ls forensics; no OP table yet. |
| 2026-11-30 | R4/R5 measured - first real characterization numbers of the project: M1 = 102.6632 mV at 1 nA, M2 = 180.7663 mV at 10 nA, M3 = 187.0183 mV at 12 nA. Decade slope 78.1031 mV/dec -> n = 1.31, weak-inversion gm/ID ceiling 29.5 S/A (L=400n, VSB=0, VDS=0.15 V, 27 C). Local M2-M3 slope ln(1.2)/6.252 mV = 29.16 S/A, 1.1% below ceiling -> markers mutually consistent and 12 nA sits in deep weak inversion. VGS* = 187.0183 mV is the step-5 bias. Step 5 re-issued: single-point dc run at VGS*, full OP table, save state. | Student marker screenshot (m00277); tutor computation; no new simulation yet. |
| 2026-11-30 | Tool lesson: ADE L dc-analysis form rejects Start=Stop ("DC: Start must be different from Stop"), so the tutor's single-point sweep instruction was invalid. Correct single-point route: disable the dc analysis entirely (Analyses-Choose-dc, uncheck Enable); with no analysis enabled, Netlist and Run performs an operating-point-only run; then Results-Print-DC Operating Points. Save the sweep state before disabling so the 0-0.6 V sweep setup is recoverable. Step 5 re-issued via OP-only run. | Student error-dialog screenshot (m00285); tutor correction; no new simulation yet. |
| 2026-11-30 | Step 5a executed as OP-only run: spectre log shows Analysis and control statement inventory = info 6 with NO dc sweep line, element.info written, CPU 2.91 s; VGS variable set to 187.0183m in ADE Variables pane. OP table (5b) still to be pasted by student. Bridge check by tutor: virtuoso-bridge status from repo dir = SSH/spectre layer OK (spectre 18.1.0.077 at /home/userhush/Program/eda/cadence/SPECTRE181/bin/spectre) but daemon = No saved connection (Virtuoso restarted since 2026-11-18, daemon died as documented); SKILL reads unavailable until student re-runs start-bridge.bat and pastes the CIW load line. Lite PSF reader exposed is ASCII-only (read_psf_ascii), ADE element.info is binary PSF, so daemon-free parsing of the existing ADE run is not the cheap route. | Student screenshots m00301-m00305 and question m00307; tutor bridge status probe; OP table pending. |
| 2026-11-30 | Bridge restored by student: start-bridge.bat + CIW load line; status daemon OK, Virtuoso PID 8727, managed tunnel userhush@192.168.30.100:65375; CIW font warning harmless. Tutor read-only SSH diagnosis of the zero-analysis run: psf/ contains ONLY info files (modelParameter/element/outputParameter/designParamVals/primitives/subckts) plus spectre.out and logFile; logFile analysisInst list has six info entries and NO dc/dcOp; spectre.out ends "spectre completes with 0 errors, 1 warning, and 0 notices". LESSON: on ADE L + Spectre 18.1 a run with zero analyses enabled writes circuit-info only, NOT an operating-point dataset; the tutor's earlier OP-only claim was wrong. The previous sweep dataset dc-dc was removed by this run. Corrected step 5: dc enabled with legal tiny range Start=187.0183m Stop=187.0184m step 0.1m AND Save DC Operating Point checked; then Results-Print-DC Operating Points. Future chart upgrade: re-run 0-0.6 V sweep with Save DC Operating Point to obtain exact OP gm per point. | Student screenshots m00336-m00338; tutor SSH ls/tail/cat read-only evidence; OP table pending. |
| 2026-11-18 | Read-only virtuoso-bridge-lite channel verified live (status OK, Virtuoso PID 17874; install D:\IC_tools\virtuoso-bridge-lite; report D:\Documents\ChatGPT\Linux learning (using CentOS 7)\VIRTUOSO_BRIDGE_SETUP_HANDOFF.md). Its read-only DB audit refutes H1 open-CG: CG MINUS wired to input-pair gates; floating-G warnings = tail devices (bias pending, S3/S4); eight floating bulks confirmed as single-member nets (S2 tie to vss!/vdd!); tb_n18_char connectivity confirmed; .cdsinit/cds.lib hashes unchanged. S2 scope corrected accordingly; input-gate DC-bias intent flagged for paper check. | Bridge setup handoff + read-only audit tables + tutor status check; no design changes. |
| 2026-12-03 | Student paused the D-batch (4.1.2d body sensitivity, still pending) for a second theory detour: why the square-law I_D,sat = 0.5 mu Cox (W/L)(VGS-VTH)^2 fails at our bias, and what the real I_D(VGS,VDS,VBS) looks like. Tutor explanation issued: WI exponential form with VTH(VBS) and n(VBS), (1-exp(-VDS/UT)) saturation factor, EKV forward-reverse ln^2(1+exp) interpolation, BSIM3v3 smooth Vgsteff structure, gds from DIBL/CLM; square-law check at VGS=0.6 V predicts 103 uA vs measured 97.83 uA (+5.6%) proving it is the SI limit, not a falsehood. D-batch resumes unchanged afterwards. | Student handwritten note photo m00695; tutor theory reply; no simulation or design changes. |
| 2026-12-04 | 4.1.2d completed: D2 wiring verified by bridge read-only audit (VDC_SRC PLUS=NM0.S, VDC_D PLUS=NM0.D, VDC_G PLUS=NM0.G, all MINUS=gnd!, NM0.B=gnd!); tracking expressions VS+VDS / VS+VGS isolate VBS. Body-effect shift 45.5 mV measured vs 48.1 mV constant-n prediction; discrepancy explained by n(VBS)=1+gamma/(2 sqrt(phi+VSB)) decreasing with reverse body bias (average vs initial). Four independent n estimates agree within 2%: log slope 1.31, OP gmb/gm 1.321, body-shift average 1.3035-1.3050, current-ratio 1.2935-1.2966. scripts/body_analysis.py + data/id_vs_vgs_vsb015.csv. Next: 4.1.2e p18 characterization. | Student D-plot screenshot m00758 with markers; tutor scp fetch and computation; no design edits beyond student D2. |
| 2026-12-08 | E1 p18 characterization completed after GUI lessons: p18 pin mirror (S top/D bottom), body-click=save vs pin-click=plot, calculator accessors are lowercase it()/vt() and instance name PM0 zero not letter O; empty-plot cause = empty Outputs pane again. Bridge half-dead daemon recovered via CIW RBStop() + reload (running_bind=unknown symptom); VM listener 65375 + Windows tunnel 65376 verified healthy by netstat. VDC_B=0.6-VSB upgrade keeps zero-VSB reference and enables later PMOS body sweep. Next: E2 tail n18 L=10u at 24 nA. | Student screenshots m00882-m00979; tutor scp + scripts/p18_analysis.py; student schematic edits only. |
| 2026-12-09 | Student reorganized workspace data into data/data_table (CSVs) and data/charts (PNGs); all analysis scripts re-pointed. p18 gm/ID chart + n18/p18 input-pair overlay produced (scripts/gmid_chart_p18.py): p18 gm/ID(0.48nA)=28.339 S/A vs n18 29.141 S/A. Session handover written: CCIA_TUTOR_HANDOFF_2026-12-09.md in workspace and identical replacement of the original handoff path (backup .backup-20261209-105000). Open objectives carried: E2 tail n18 L=10u at 24 nA, E3 top p18 L=10u at 12 nA, then section 4.2 bias/stage. | Tutor charts + handoff; student folder reorganization; no simulation or design changes. |
| 2026-12-09 | E2 tail n18 L=10u DONE (4.1.2e second half). tb_tail_char = copy of tb_n18_char with NM0 l=10u w=10u m=1, VS=0 (zero-VSB reference), VDS=0.15, dc VGS 0->0.6 step 2m + Save DC OP, save NM0:s/g/b/d; netlist verified by SSH read-only. 301-point CSV exported (id_vs_vgs_tail.csv) and fetched; scripts/gmid_chart_tail.py central difference: VGS*(12nA)=259.7415 mV, 24nA=285.5831 mV (student marker 285.5743 confirms); WI 77.793 mV/dec, n=1.3062, ceiling 29.599 S/A (input n=1.3057); at its bias x=I/(W/L)=12nA (25x the input's 0.48nA) gm/ID=27.245 S/A, gm=326.942 nS -> MODERATE inversion, not deep WI; same-density gm/ID matches input within ~2% (x=12nA: tail 27.245 vs input 26.719) confirming size-independence; same-density VGS offset ~-41 mV => VTH_tail~405 mV vs input 446.625 mV (long-L lowers VTH). Branch current = 12 nA (series 4-device stack); 24 nA is total stage current (reference marker only). The ~0.30 V prediction missed because it assumed equal VTH + pure-WI nU_T*ln25; actual density shift g(12)-g(0.48)=114.5 mV (MI) plus dVTH~-41 mV. Deliverables data/data_table/{id_vs_vgs_tail,gmid_chart_tail}.csv + data/charts/gmid_chart_tail.png. Next: E3 top p18 L=10u at 12 nA. | Student ADE/plot screenshots + CSV export; tutor scp + computation; student cell copy only. |
| 2026-12-09 | E3 top p18 L=10u DONE; 4.1.2e CLOSED. tb_p18_tail_char = copy of tb_p18_char with PM0 l=10u w=10u m=1; VSD=0.15, VSB=0, VSG pane 0.3 (designParamVals.info verified: temp 27, all tt corner deltas 0); dc VSG 0->0.6 step 200u; |Id| plotted as i/PM0/S (source current = +|Id| at DC since Ig=Ib=0, so no abs wrapper needed) after a hand-by-hand ViVA calculator lesson (abs(it("/PM0/D")) equivalent; wrong-name trap PMOS/letter-O gives red stack row); state7_p18 saved. 3001-point CSV id_vs_vgs_p18_tail.csv fetched; scripts/gmid_chart_p18_tail.py central difference: VSG*(12nA)=335.3685 mV, 24nA=362.8163 mV; WI(80-160mV) 74.676 mV/dec, n=1.2539, ceiling 30.834 S/A (plateau max 30.884 at 117.6 mV); at its bias x=12nA gm/ID=25.8114 S/A, gm=309.736 nS (moderate inversion); same-density gm/ID vs p18 input within ~3% (x=12nA: 25.811 vs 24.967), same-density VSG offset -32..-38 mV => long-L lowers |VTH|. Prediction 0.32-0.33 V slightly low (actual 0.3354 V) because dVTH ~ -32 mV, not -40. All four characterization curves (n18/p18 input + n18/p18 tail) now complete -> next section 4.2 bias network / full-stage OP and AC (S3/S4). | Student calculator/plot screenshots + CSV export + state7; tutor scp + computation; student cell copy only. |

| 2026-12-11 | S3-A first controlled DC point (run 2026-12-10 21:57 VM). Standalone cell with VDD_SRC 0.6 V, VSS_SRC 0 V and four ideal gate sources: VBN2=0.2597 (net8), VBP2=0.2646 (net20), VBN1=0.3825 (net16), VBP1=0.153 (net26); legal tiny dc sweep VBN2 0.2597→0.2598 step 0.1m with Save DC OP forces an OP dataset. Result: supply 23.976 nA ⇒ 11.988 nA per branch; MN2 VGS 0.2597/VDS 0.1510 sat, MN1 0.2315/0.2854 sat, MP2 VSG 0.3354/VSD 0.1374 sat, MP1 VSG 0.3096/VSD 0.0262 TRIODE; VOP=VON=0.4364 (target 0.3). Insight: fixed ideal gate biases leave the push-pull output CM undefined; 0.4364 is the valid CM-free settle point. S4 must add replica bias/CM definition. Main-stage ADE state not yet saved; no pre-S4 cellview backup yet. | Tutor SSH read of psf/spectre.dc re-confirmed at S4 start; student screenshots from the S3-A session. |