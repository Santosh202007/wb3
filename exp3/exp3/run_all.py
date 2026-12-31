"""Run every experiment in its own Python process, with an output log."""
from pathlib import Path
import subprocess
import sys

folder = Path(__file__).resolve().parent
scripts = [f"exp{i}.py" for i in range(1, 6)] + [
    f"challenge{i}.py" for i in range(1, 4)
]
log = folder / "my_practical_output.txt"
failed = []
with log.open("w", encoding="utf-8") as handle:
    for script in scripts:
        heading = f"\n{'=' * 55}\n{script}\n{'=' * 55}\n"
        print(heading, end="", flush=True)
        handle.write(heading)
        run = subprocess.run([sys.executable, str(folder / script)],
                             cwd=folder, capture_output=True, text=True)
        output = run.stdout + run.stderr
        print(output, end="")
        handle.write(output)
        if run.returncode:
            failed.append(script)
    summary = ("Failed: " + ", ".join(failed)) if failed else "All 8 programs ran successfully."
    print("\n" + summary)
    handle.write("\n" + summary + "\n")
print("Output saved to:", log)
sys.exit(bool(failed))
