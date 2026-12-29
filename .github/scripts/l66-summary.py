"""Turn a JUnit XML report into a Markdown job summary."""
import sys
import xml.etree.ElementTree as ET

suite = ET.parse(sys.argv[1]).getroot().find("testsuite")
total, failed = int(suite.get("tests")), int(suite.get("failures"))
errors, skipped = int(suite.get("errors")), int(suite.get("skipped"))
print("### Test results\n")
print(f"{total} tests: {total - failed - errors - skipped} passed, "
      f"{failed} failed, {errors} errors, {skipped} skipped, "
      f"{float(suite.get('time')):.1f} s\n")
slow = sorted(suite.iter("testcase"), key=lambda t: -float(t.get("time")))
print("| Slowest test | Seconds |\n|---|---|")
for case in slow[:5]:
    print(f"| `{case.get('name')}` | {float(case.get('time')):.2f} |")
