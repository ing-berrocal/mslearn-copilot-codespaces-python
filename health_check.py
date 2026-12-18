import sys
import urllib.error
import urllib.request

DEFAULT_URL = "http://localhost:5000/health"


def check_health(url=DEFAULT_URL, timeout=5):
    try:
        with urllib.request.urlopen(url, timeout=timeout) as response:
            body = response.read().decode("utf-8", errors="replace")
            return True, f"{response.status} {body}"
    except urllib.error.HTTPError as e:
        return False, f"{e.code} {e.reason}"
    except (urllib.error.URLError, OSError) as e:
        return False, str(e)


if __name__ == "__main__":
    url = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_URL
    ok, message = check_health(url)
    print(f"{'OK' if ok else 'FAIL'}: {url} -> {message}")
    sys.exit(0 if ok else 1)
