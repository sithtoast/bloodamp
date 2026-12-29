"""Makes a small program around the decoders in the packages a project of its own, for the check scripts."""
import os, re, subprocess

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")

def build(tmp, tool, program, caps):
    """Builds `program` with what package.blood depends on. Answers what Blood said if that failed."""
    src = os.path.join(tmp, "src")
    os.mkdir(src)
    with open(os.path.join(src, "main.blood"), "w") as f: f.write(program)
    with open(os.path.join(ROOT, "package.blood")) as f: deps = re.search(r"^    deps: \[\n.*?^    \],?\n", f.read(), re.S | re.M).group(0)
    # Blood's own packages are for the web, which decoders have no use for.
    deps = re.sub(r".*source: \.Blood.*\n", "", deps)
    with open(os.path.join(tmp, "package.blood"), "w") as f: f.write('Package {\n    name: "bloodamp"\n    entry: "bloodamp.main"\n    caps: [%s]\n%s}\n' % (caps, deps))
    with open(os.path.join(ROOT, "package.lock")) as f: lock = re.sub(r"    LockedDep \{\n(?:      .*\n)*?      path: \"pkg/(?:.*\n)*?    \}\n", "", f.read())
    with open(os.path.join(tmp, "package.lock"), "w") as f: f.write(lock)
    said = ""
    for what in (["pkg", "fetch"], ["build", "bloodamp.main", "-o", tool]):
        run = subprocess.run([os.path.abspath(os.path.join(ROOT, "tools/env")), "blood", *what], cwd=tmp, capture_output=True, text=True)
        said += run.stdout + run.stderr
        if run.returncode: break
    return None if os.path.exists(tool) else said
