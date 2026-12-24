import re

with open("cache/fbxbind/pyproject.toml", "r") as f:
    content = f.read()

# Pin the build requirement to the SIP version supported by the FBX bindings.
sip_requirement, replacements = re.subn(
    r"sip\s*>=\s*6\.13\.1",
    "sip==6.6.2",
    content,
)
if replacements > 1 or (
    replacements == 0 and not re.search(r"sip\s*==\s*6\.6\.2", content)
):
    raise RuntimeError(
        f"Expected one sip>=6.13.1 requirement in pyproject.toml, found {replacements}."
    )
content = sip_requirement

# Locate the existing block and inject the flag right underneath it
target = "[tool.sip.bindings.fbx_module]"
patched = f"{target}\npep484-pyi = true"

if target not in content:
    raise RuntimeError(f"Could not find {target} in pyproject.toml.")
if "pep484-pyi" not in content:
    content = content.replace(target, patched)

with open("cache/fbxbind/pyproject.toml", "w") as f:
    f.write(content)
print("Pinned SIP to 6.6.2 and enabled PEP 484 type stubs.")
