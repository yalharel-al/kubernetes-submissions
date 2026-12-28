import signal
import threading
import uuid
from datetime import datetime, timezone

INTERVAL_SECONDS = 5

stop = threading.Event()


def main():
    for sig in (signal.SIGTERM, signal.SIGINT):
        signal.signal(sig, lambda *_: stop.set())

    value = str(uuid.uuid4())  # generated once, held only in memory

    while not stop.is_set():
        now = datetime.now(timezone.utc).isoformat(timespec="milliseconds")
        print(f"{now.replace('+00:00', 'Z')}: {value}", flush=True)
        stop.wait(INTERVAL_SECONDS)


if __name__ == "__main__":
    main()
