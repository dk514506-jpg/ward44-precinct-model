import sys, hashlib, os, urllib.request, urllib.error, csv, time

MAX_RETRIES = 3

def main():
    url, purpose, outfile, logpath = sys.argv[1:5]
    attempts = 0
    last_err = None
    payload = None
    while attempts < MAX_RETRIES:
        attempts += 1
        try:
            with urllib.request.urlopen(url, timeout=60) as r:
                payload = r.read()
            last_err = None
            break
        except Exception as exc:
            last_err = exc
            with open(logpath, "a", newline="") as fh:
                w = csv.writer(fh)
                w.writerow([url, purpose, "FAILED-ATTEMPT-%d" % attempts, 0,
                            "ERR:%s:%s" % (type(exc).__name__, str(exc)[:120])])
            time.sleep(1)
    if payload is None:
        with open(logpath, "a", newline="") as fh:
            w = csv.writer(fh)
            w.writerow([url, purpose, "DECLARED-FAILED-AFTER-3", 0,
                        "ERR:%s" % str(last_err)[:120]])
        print("DECLARED-FAILED-AFTER-3", purpose)
        return 2
    os.makedirs(os.path.dirname(outfile), exist_ok=True)
    with open(outfile, "wb") as fh:
        fh.write(payload)
    sha = hashlib.sha256(payload).hexdigest()
    new = not os.path.exists(logpath) or os.path.getsize(logpath) == 0
    with open(logpath, "a", newline="") as fh:
        w = csv.writer(fh)
        if new:
            w.writerow(["url", "purpose", "status", "bytes", "sha256_of_saved_sample"])
        w.writerow([url, purpose, "FETCHED", len(payload), sha])
    print("bytes=%d sha256=%s" % (len(payload), sha))
    return 0

if __name__ == "__main__":
    sys.exit(main())
