"""SNMP constants."""

DOMAIN = "snmp_ui"

# Keys used inside a config entry's `options[CONF_SENSORS]` list.
CONF_SENSORS = "sensors"
CONF_SENSOR_ID = "id"
CONF_UNIT = "unit_of_measurement"  # optional per-sensor unit, e.g. "%"
CONF_VALUE_MAP = "value_map"  # optional {"raw value": "display text"} dict, e.g. status codes
CONF_VALUE_TYPE = "value_type"  # optional native value type override, currently only "int"
CONF_STATE_CLASS = "state_class"  # optional HA state_class, e.g. "total_increasing"

UNIT_PAGES = "pages"

# Keys used inside a config entry's `data` dict to store device-level
# properties (as opposed to sensors) discovered automatically, so they can
# be shown under "Device info" instead of as separate entities.
CONF_MODEL = "model"
CONF_SERIAL_NUMBER = "serial_number"

UNIT_PERCENT = "%"

# Discovery / network scan (printer auto-detection)
CONF_SUBNET = "subnet"
SCAN_MAX_HOSTS = 1024  # Refuse to scan networks larger than this
SCAN_CONCURRENCY = 32  # Max simultaneous SNMP probes during a scan
SCAN_TIMEOUT = 2.0  # Seconds per probe during a scan

# Printer MIB OIDs (RFC 3805) used to auto-detect printers and auto-create
# their sensors. Only the "Host Resources printer status" OID is required
# for a device to be *recognized* as a printer - all other OIDs are best
# effort and simply skipped if a given device doesn't support them.
OID_PRINTER_STATUS = "1.3.6.1.2.1.25.3.5.1.1.1"  # hrPrinterStatus - printer marker
OID_DEVICE_MODEL = "1.3.6.1.2.1.25.3.2.1.3.1"  # hrDeviceDescr
OID_SERIAL_NUMBER = "1.3.6.1.2.1.43.5.1.1.17.1"  # prtGeneralSerialNumber
OID_PRINTER_NAME = "1.3.6.1.2.1.43.5.1.1.16.1"  # prtGeneralPrinterName
OID_TOTAL_PAGES = "1.3.6.1.2.1.43.10.2.1.4.1.1"  # prtMarkerLifeCount
OID_MARKER_SUPPLIES_DESCRIPTION = "1.3.6.1.2.1.43.11.1.1.6.1"  # prtMarkerSuppliesDescription (walk)
OID_MARKER_SUPPLIES_LEVEL = "1.3.6.1.2.1.43.11.1.1.9.1"  # prtMarkerSuppliesLevel
OID_MARKER_SUPPLIES_MAX = "1.3.6.1.2.1.43.11.1.1.8.1"  # prtMarkerSuppliesMaxCapacity
OID_DETECTED_ERROR_STATE = "1.3.6.1.2.1.25.3.5.1.2.1"  # hrPrinterDetectedErrorState (bitmask)
OID_CONSOLE_DISPLAY_TEXT = "1.3.6.1.2.1.43.16.5.1.2.1.1"  # prtConsoleDisplayBufferText
OID_COVER_DESCRIPTION = "1.3.6.1.2.1.43.6.1.1.3"  # prtCoverDescription (walk)
OID_COVER_STATUS = "1.3.6.1.2.1.43.6.1.1.4"  # prtCoverStatus
OID_INPUT_DESCRIPTION = "1.3.6.1.2.1.43.8.2.1.13.1"  # prtInputDescription (walk) - "Tray 1", "Tray 2", ...
OID_INPUT_CURRENT_LEVEL = "1.3.6.1.2.1.43.8.2.1.10.1"  # prtInputCurrentLevel
OID_INPUT_MAX_CAPACITY = "1.3.6.1.2.1.43.8.2.1.9.1"  # prtInputMaxCapacity (not auto-added by default)

# Generic MIB-II + Bridge-MIB + IF-MIB OIDs used to auto-detect network
# switches and auto-create their sensors. `dot1dBaseNumPorts` only exists on
# devices implementing the Bridge-MIB (RFC 4188), i.e. actual switches/
# bridges - that's the detection OID, analogous to hrPrinterStatus above.
OID_SYS_DESCR = "1.3.6.1.2.1.1.1.0"  # sysDescr
OID_SYS_NAME = "1.3.6.1.2.1.1.5.0"  # sysName
OID_DOT1D_BASE_NUM_PORTS = "1.3.6.1.2.1.17.1.2.0"  # dot1dBaseNumPorts - switch marker
OID_IF_DESCR = "1.3.6.1.2.1.2.2.1.2"  # ifDescr (walk, one row per port)
OID_IF_OPER_STATUS = "1.3.6.1.2.1.2.2.1.8"  # ifOperStatus - 1=up, 2=down, 3=testing, ...

CONF_ACCEPT_ERRORS = "accept_errors"
CONF_AUTH_KEY = "auth_key"
CONF_AUTH_PROTOCOL = "auth_protocol"
CONF_BASEOID = "baseoid"
CONF_COMMUNITY = "community"
CONF_DEFAULT_VALUE = "default_value"
CONF_PRIV_KEY = "priv_key"
CONF_PRIV_PROTOCOL = "priv_protocol"
CONF_VERSION = "version"
CONF_VARTYPE = "vartype"

DEFAULT_AUTH_PROTOCOL = "none"
DEFAULT_COMMUNITY = "public"
DEFAULT_HOST = "localhost"
DEFAULT_NAME = "SNMP"
DEFAULT_PORT = "161"
DEFAULT_PRIV_PROTOCOL = "none"
DEFAULT_TIMEOUT = 8

# Polling behaviour for sensors. pysnmp retries a timed-out request 5 times
# by default, so the old 8 s timeout meant up to 6 x 8 s = 48 s per request
# against a switched-off device - far longer than the 10 s poll interval.
# 1 attempt + 1 retry at 3 s each keeps a dead host's worst case at ~6 s.
POLL_TIMEOUT = 3
POLL_RETRIES = 1
# After a device fails to answer, its sensors skip polling for this many
# seconds instead of each one timing out again on every 10 s cycle.
OFFLINE_BACKOFF = 30
DEFAULT_VERSION = "1"
DEFAULT_VARTYPE = "none"

SNMP_VERSIONS = {"1": 0, "2c": 1, "3": None}

MAP_AUTH_PROTOCOLS = {
    "none": "usmNoAuthProtocol",
    "hmac-md5": "usmHMACMD5AuthProtocol",
    "hmac-sha": "usmHMACSHAAuthProtocol",
    "hmac128-sha224": "usmHMAC128SHA224AuthProtocol",
    "hmac192-sha256": "usmHMAC192SHA256AuthProtocol",
    "hmac256-sha384": "usmHMAC256SHA384AuthProtocol",
    "hmac384-sha512": "usmHMAC384SHA512AuthProtocol",
}

MAP_PRIV_PROTOCOLS = {
    "none": "usmNoPrivProtocol",
    "des": "usmDESPrivProtocol",
    "3des-ede": "usm3DESEDEPrivProtocol",
    "aes-cfb-128": "usmAesCfb128Protocol",
    "aes-cfb-192": "usmAesCfb192Protocol",
    "aes-cfb-256": "usmAesCfb256Protocol",
}
