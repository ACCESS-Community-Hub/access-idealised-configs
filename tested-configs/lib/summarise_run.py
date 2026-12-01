#!/usr/bin/env python
"""Summarise one finished payu/MOM6 run for the website.

    python summarise_run.py NAME CONTROL_DIR ARCHIVE_DIR OUT_DIR [REFERENCE_DIR]

NAME          experiment name (e.g. double_gyre)
CONTROL_DIR   payu control directory (holds config.yaml and manifests/)
ARCHIVE_DIR   payu archive directory for this experiment (holds output000/)
OUT_DIR       where to write summary.json, ocean.stats
REFERENCE_DIR (optional) directory holding the MOM_parameter_doc.all that the
              upstream repository ships, to report which parameters changed.

Everything written here is generated: do not edit by hand.
"""
import glob
import json
import os
import re
import sys

import yaml

name, control, archive, outdir = sys.argv[1:5]
reference = sys.argv[5] if len(sys.argv) > 5 else None
os.makedirs(outdir, exist_ok=True)
out0 = os.path.join(archive, "output000")
summary = {"name": name, "control_dir": control, "output_dir": out0}


# --- 1. Did it run? -------------------------------------------------------------
def read_text(path):
    return open(path, errors="replace").read() if os.path.exists(path) else ""


# The energy/statistics file is "ocean.stats" unless ENERGYFILE says otherwise
# (e.g. MESO_025_23L uses "timestats").
m = re.search(r'^ENERGYFILE\s*=\s*"([^"]+)"',
              read_text(os.path.join(out0, "MOM_parameter_doc.all")), flags=re.M)
STATS = m.group(1) if m else "ocean.stats"
summary["stats_file"] = STATS
stats_txt = read_text(os.path.join(out0, STATS))
stats_lines = [l for l in stats_txt.splitlines() if l.strip()]
summary["ocean_stats_tail"] = stats_lines[-4:]
summary["ok"] = len(stats_lines) > 2 and "NaN" not in stats_txt
if stats_txt:
    open(os.path.join(outdir, "ocean.stats"), "w").write(stats_txt)
if not summary["ok"]:
    # payu leaves a failed run in the work directory: keep the end of its logs
    # payu moves the logs of a failed model run to archive/error_logs/mom6.<jobid>.err;
    # a run that died later (e.g. while archiving) leaves them in the work directory.
    work = os.path.join(os.path.dirname(os.path.dirname(archive)), "work", name)
    for log in ["mom6.err", "mom6.out"]:
        stem = log.split(".")[0] + ".*." + log.split(".")[1]
        candidates = sorted(glob.glob(os.path.join(archive, "error_logs", stem)), key=os.path.getmtime)
        txt = (read_text(candidates[-1]) if candidates else "") or \
            read_text(os.path.join(work, log)) or read_text(os.path.join(out0, log))
        fatal = [l for l in txt.splitlines() if "FATAL" in l or "ERROR" in l]
        if txt:
            summary["failure_log"] = (fatal[:5] + ["..."] if fatal else []) + txt.splitlines()[-25:]
            break
    if "failure_log" not in summary:
        summary["failure_log"] = ["no output and no log found: the job probably never started "
                                  "(check the payu submission log)"]

# --- 2. What was run? (payu manifests hold the exe + input md5 hashes) --------
def load_manifest(fname):
    path = os.path.join(control, "manifests", fname)
    if not os.path.exists(path):
        return {}
    docs = list(yaml.safe_load_all(open(path)))
    entries = docs[-1] or {}
    return {k.replace("work/", ""): {"fullpath": v.get("fullpath"),
                                      "md5": v.get("hashes", {}).get("md5")}
            for k, v in entries.items()}


summary["exe"] = load_manifest("exe.yaml")
summary["inputs"] = load_manifest("input.yaml")
summary["config_yaml"] = read_text(os.path.join(control, "config.yaml"))

# --- 2b. Run-time environment recorded by payu (output000/env.yaml) ------------
ENV_KEYS = ("PAYU_TELEMETRY_ENV_VERSION", "LOADEDMODULES", "LD_LIBRARY_PATH", "PBS_QUEUE",
            "PBS_NCPUS", "PBS_NCI_NCPUS_PER_NODE", "OMPI_MCA_", "UCX_", "FI_", "I_MPI_")
env_path = os.path.join(out0, "env.yaml")
if os.path.exists(env_path):
    env = yaml.safe_load(open(env_path)) or {}
    summary["env"] = {k: str(v) for k, v in sorted(env.items())
                      if any(k == key or (key.endswith("_") and k.startswith(key)) for key in ENV_KEYS)}

# --- 3. PBS resource usage (from the model job's .o file) ---------------------
pbs_logs = sorted(glob.glob(os.path.join(archive, "pbs_logs", "*.o*")) +
                  glob.glob(os.path.join(control, "*.o[0-9]*")), key=os.path.getmtime)
if pbs_logs:
    log = read_text(pbs_logs[-1])
    usage = {}
    for key in ["Job Id", "Exit Status", "Service Units", "NCPUs Requested",
                "Walltime Used", "Memory Used"]:
        m = re.search(re.escape(key) + r":\s+([^\s]+)", log)
        if m:
            usage[key] = m.group(1)
    summary["pbs"] = usage
    summary["pbs_log"] = os.path.basename(pbs_logs[-1])

# --- 4. Parameters changed relative to the upstream MOM_parameter_doc.all ------
def params(path):
    """Return {PARAM: value-string} from a MOM_parameter_doc file."""
    out = {}
    for line in read_text(path).splitlines():
        m = re.match(r"^([A-Z][A-Z0-9_]*)\s*=\s*(.*?)\s*(!.*)?$", line)
        if m:
            out[m.group(1)] = m.group(2)
    return out


new_doc = os.path.join(out0, "MOM_parameter_doc.all")
if not os.path.exists(new_doc):          # payu may have moved it to control/docs
    new_doc = os.path.join(control, "docs", "MOM_parameter_doc.all")
KEY_PARAMS = ["NIGLOBAL", "NJGLOBAL", "NK", "GRID_CONFIG", "TOPO_CONFIG", "REENTRANT_X",
              "REENTRANT_Y", "USE_REGRIDDING", "REGRIDDING_COORDINATE_MODE", "BOUSSINESQ",
              "ENABLE_THERMODYNAMICS", "EQN_OF_STATE", "THICKNESS_CONFIG", "TS_CONFIG",
              "WIND_CONFIG", "BUOY_CONFIG", "ICE_SHELF", "DT", "DT_THERM", "DAYMAX", "TIMEUNIT"]
all_params = params(new_doc)
summary["key_params"] = {k: all_params[k] for k in KEY_PARAMS if k in all_params}
if reference and os.path.exists(os.path.join(reference, "MOM_parameter_doc.all")):
    ref, new = params(os.path.join(reference, "MOM_parameter_doc.all")), params(new_doc)
    summary["param_changes"] = {
        "added": sorted(set(new) - set(ref)),
        "removed": sorted(set(ref) - set(new)),
        "changed": {k: [ref[k], new[k]] for k in sorted(set(ref) & set(new)) if ref[k] != new[k]},
    }

# --- 5. Output files ------------------------------------------------------------
ncfiles = sorted(glob.glob(os.path.join(out0, "*.nc")))
summary["output_files"] = {os.path.basename(f): os.path.getsize(f) for f in ncfiles}

json.dump(summary, open(os.path.join(outdir, "summary.json"), "w"), indent=1, default=str)
print(name, "ok" if summary["ok"] else "FAILED")
