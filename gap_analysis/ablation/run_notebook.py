"""Execute a notebook top to bottom with jupyter_client (nbconvert is not installed in myenv).

    python run_notebook.py <notebook.ipynb> [kernel_name=myenv] [first_code_cell=1]

Every line a cell prints is echoed to stdout as it arrives (redirect to a log to follow progress),
and the notebook is written back to disk, with outputs, after EVERY cell -- so finished cells are
kept even if the run is interrupted. Exits non-zero on the first cell error.
Code cells numbered below first_code_cell (1-based) are skipped and keep their existing outputs.
"""
import json
import os
import sys
import time
from queue import Empty

from jupyter_client.manager import KernelManager

path = os.path.abspath(sys.argv[1])
kernel = sys.argv[2] if len(sys.argv) > 2 else "myenv"
first = int(sys.argv[3]) if len(sys.argv) > 3 else 1


def log(msg):
    print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] {msg}", flush=True)


def save(nb):
    tmp = path + ".tmp"
    with open(tmp, "w") as f:
        json.dump(nb, f, indent=1)
    os.replace(tmp, path)


nb = json.load(open(path))
km = KernelManager(kernel_name=kernel)
km.start_kernel(cwd=os.path.dirname(path))
kc = km.client()
kc.start_channels()
kc.wait_for_ready(timeout=120)
log(f"kernel '{kernel}' ready; executing {path}")

code_cells = [c for c in nb["cells"] if c["cell_type"] == "code"]
failed = False
try:
    for count, cell in enumerate(code_cells, start=1):
        if count < first:
            continue
        src = cell["source"] if isinstance(cell["source"], str) else "".join(cell["source"])
        log(f"cell {count}/{len(code_cells)} started")
        msg_id = kc.execute(src)
        outputs = []
        while True:
            try:
                msg = kc.get_iopub_msg(timeout=6 * 3600)
            except Empty:
                raise RuntimeError("no kernel output for 6 h -- aborting")
            if msg["parent_header"].get("msg_id") != msg_id:
                continue
            t, c = msg["msg_type"], msg["content"]
            if t == "status" and c["execution_state"] == "idle":
                break
            if t == "stream":
                sys.stdout.write(c["text"]); sys.stdout.flush()
                if outputs and outputs[-1]["output_type"] == "stream" and outputs[-1]["name"] == c["name"]:
                    outputs[-1]["text"] += c["text"]
                else:
                    outputs.append({"output_type": "stream", "name": c["name"], "text": c["text"]})
            elif t in ("display_data", "execute_result"):
                o = {"output_type": t, "data": c["data"], "metadata": c.get("metadata", {})}
                if t == "execute_result":
                    o["execution_count"] = count
                outputs.append(o)
            elif t == "error":
                outputs.append({"output_type": "error", "ename": c["ename"], "evalue": c["evalue"],
                                "traceback": c["traceback"]})
                log(f"ERROR in cell {count}: {c['ename']}: {c['evalue']}")
                failed = True
        cell["outputs"] = outputs
        cell["execution_count"] = count
        save(nb)
        log(f"cell {count}/{len(code_cells)} finished; notebook saved")
        if failed:
            break
finally:
    kc.stop_channels()
    km.shutdown_kernel(now=True)

log("FAILED" if failed else "ALL CELLS DONE -- executed notebook saved")
sys.exit(1 if failed else 0)
