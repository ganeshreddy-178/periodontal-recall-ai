"""Stage 7 — Verify GitHub Pages deployment is live and serving content."""
import os
import sys
import time
import requests

BASE_URL = os.getenv("BASE_URL", "https://ganeshreddy-178.github.io/periodontal-recall-ai/")
MAX_RETRIES = 10
RETRY_DELAY = 30


def verify_deployment():
    print(f"\n{'='*60}")
    print(f"  DEPLOYMENT VERIFICATION")
    print(f"  URL: {BASE_URL}")
    print(f"{'='*60}")

    for attempt in range(1, MAX_RETRIES + 1):
        print(f"\n  Attempt {attempt}/{MAX_RETRIES}...")
        try:
            resp = requests.get(BASE_URL, timeout=30, allow_redirects=True)
            status = resp.status_code
            content = resp.text

            print(f"  HTTP Status: {status}")
            print(f"  Content Length: {len(content)} bytes")

            if status == 200:
                checks = {
                    "HTTP 200": True,
                    "HTML content": "<html" in content.lower() or "<!DOCTYPE" in content.lower(),
                    "Flutter/Dart app": any(k in content for k in ["main.dart.js", "flutter", "flutter_bootstrap"]),
                }
                print("\n  Deployment Checks:")
                all_pass = True
                for check, result in checks.items():
                    icon = "✅" if result else "❌"
                    print(f"    {icon} {check}: {'PASS' if result else 'FAIL'}")
                    if not result:
                        all_pass = False

                if checks["HTTP 200"] and checks["HTML content"]:
                    print(f"\n  ✅ DEPLOYMENT VERIFIED SUCCESSFULLY")
                    return True
                else:
                    print(f"\n  ⚠️  Partial content — retrying...")
            else:
                print(f"  ❌ Non-200 status: {status}")

        except requests.exceptions.ConnectionError as e:
            print(f"  ⚠️  Connection error: {e}")
        except requests.exceptions.Timeout:
            print(f"  ⚠️  Timeout — site may still be deploying")
        except Exception as e:
            print(f"  ⚠️  Error: {e}")

        if attempt < MAX_RETRIES:
            print(f"  Waiting {RETRY_DELAY}s before retry...")
            time.sleep(RETRY_DELAY)

    print(f"\n  ❌ DEPLOYMENT VERIFICATION FAILED after {MAX_RETRIES} attempts")
    return False


if __name__ == "__main__":
    success = verify_deployment()
    sys.exit(0 if success else 1)
