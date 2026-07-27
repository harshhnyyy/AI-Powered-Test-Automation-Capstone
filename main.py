# main.py
import subprocess
import sys

def run_tests():
    """Run pytest with HTML report generation."""
    result = subprocess.run([
        sys.executable, "-m", "pytest",
        "tests/",
        "-v",
        "--html=reports/report.html",
        "--self-contained-html"
    ])
    return result.returncode

if __name__ == "__main__":
    exit_code = run_tests()
    sys.exit(exit_code)