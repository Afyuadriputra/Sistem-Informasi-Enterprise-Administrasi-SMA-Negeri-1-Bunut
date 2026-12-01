import subprocess
import sys

def run(cmd):
    try:
        res = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        return res.stdout.strip() if res.stdout.strip() else res.stderr.strip()
    except Exception as e:
        return str(e)

print('Python:', sys.version)
print('Node:', run('node -v'))
print('NPM:', run('npm -v'))
print('NPX Playwright:', run('npx playwright --version'))

try:
    import playwright
    print('Python Playwright module available:', playwright.__file__)
except ImportError:
    print('Python Playwright module: not installed in current python')
