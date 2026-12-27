"""Makes a decoder and a small program around it a project of its own, for the check scripts."""
import glob, os, re, shutil, subprocess

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")

def build(tmp, tool, program, parts, caps):
    """Builds `program` with the files in src that `parts` name, and what package.blood depends on. Answers what Blood said if that failed."""
    src = os.path.join(tmp, "src")
    os.mkdir(src)
    for part in parts:
        for path in glob.glob(os.path.join(ROOT, "src", part + ".blood")): shutil.copy(path, src)
    with open(os.path.join(src, "main.blood"), "w") as f: f.write(program)
    with open(os.path.join(ROOT, "package.blood")) as f: deps = re.search(r"^    deps: \[\n.*?^    \],?\n", f.read(), re.S | re.M).group(0)
    with open(os.path.join(tmp, "package.blood"), "w") as f: f.write('Package {\n    name: "bloodamp"\n    entry: "bloodamp.main"\n    caps: [%s]\n%s}\n' % (caps, deps))
    shutil.copy(os.path.join(ROOT, "package.lock"), tmp)
    said = ""
    for what in (["pkg", "fetch"], ["build", "bloodamp.main", "-o", tool]):
        run = subprocess.run([os.path.abspath(os.path.join(ROOT, "tools/env")), "blood", *what], cwd=tmp, capture_output=True, text=True)
        said += run.stdout + run.stderr
        if run.returncode: break
    return None if os.path.exists(tool) else said
