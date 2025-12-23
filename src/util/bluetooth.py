import bluetooth
import util.log as log

SCAN_DURATION_SECONDS = 15 # スキャン時間（秒）

def scan_bluetooth_devices():
    try:
        devices = bluetooth.discover_devices(duration=SCAN_DURATION_SECONDS, lookup_names=False)
        return set(devices)
    except Exception as e:
        log.write_error_log(e)
        return None
