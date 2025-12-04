import subprocess

def run_asm():
    out = subprocess.run(
        ["emu8086.exe", "life.asm"],
        capture_output=True,
        text=True
    )
    return out.stdout
