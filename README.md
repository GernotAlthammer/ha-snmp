#  HA-SNMP - SNMP Integration for Home Assistant with UI Setup

[![Home Assistant](https://img.shields.io/badge/Home%20Assistant-integration-41BDF5?logo=home-assistant)](https://www.home-assistant.io/)
[![hacs_badge](https://img.shields.io/badge/HACS-Custom-orange.svg)](https://github.com/hacs/integration)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Home Assistant SNMP integration with UI setup, distributed as a [HACS](https://hacs.xyz/) custom integration.

It started as a copy of Home Assistant's built-in `snmp` platform with a config flow added, so devices and sensors can be set up from **Settings → Devices & Services** instead of `configuration.yaml`.

**Domain: `snmp_ui`** (not `snmp`). Home Assistant loads a `custom_components/<domain>` folder *instead of* a built-in integration with the same domain, not alongside it - so if this integration used the `snmp` domain, it would silently disable Home Assistant's built-in SNMP integration for everyone who installs it, and shadow any future core updates to it. Using `snmp_ui` keeps this integration fully independent: the built-in `snmp` integration (and any YAML config using `platform: snmp`) keeps working completely undisturbed, side by side with this one.

Once the device and its entities are configured, the entities will be shown as unavailable if the device is offline.

## 📥 Installation (HACS)

1. HACS → Integrations → ⋮ → Custom repositories → add `https://github.com/GernotAlthammer/ha-snmp` as type *Integration*.
2. Install "SNMP (UI Setup)" and restart Home Assistant.

## ⚙️ Adding a device

**Settings → Devices & Services → Add Integration → SNMP (UI Setup)** offers four ways in:

### ✨ Automatically via mDNS (zeroconf) - printers only

Many network printers announce themselves via mDNS/Bonjour. When Home Assistant sees such an announcement, it silently probes the device's SNMP printer-status OID (with the default `public` community, v2c then v1) - if that succeeds, a **discovery card** shows up under Settings → Devices & Services with the printer's model, ready to confirm. Confirming builds the full sensor set automatically, exactly like the network scan below. If the printer isn't reachable via SNMP (e.g. AirPrint/IPP-only, or a non-default community), no card is shown - use one of the other methods instead.

Network switches generally don't announce themselves via mDNS, so this discovery path only applies to printers; use the subnet scan below for switches.

### 🖥️ Manually

1. Choose **Enter a device manually**.
2. Enter the device's IP address (or hostname), port (default `161`) and SNMP version (`1`, `2c` or `3`).
   * For SNMP v3 you'll be asked for the username, auth/priv protocols and keys on the next screen.
3. Submitting creates a device entry with no sensors yet - add them as described below.

### ⚡ Automatic printer discovery (subnet scan)

1. Choose **Scan the network for printers**.
2. Enter a subnet (e.g. `192.168.1.0/24`), the SNMP version (`1`/`2c`) and community used by your printers.
3. Home Assistant probes every address in that subnet for SNMP's printer-status OID. Devices that answer are listed with their model.
4. Pick which of the found printers to add (all are pre-selected). For each one, a device is created and populated automatically - no OIDs to type in:
   * **Model** and **Serial Number** are stored as device properties and shown under the device's "Device info" section, not as separate sensors.
   * **Status** – shown as plain text (`Idle`, `Printing`, `Warming Up`, ...) rather than the raw numeric code, decoded using the standard Host Resources MIB (`hrPrinterStatus`) meanings, which are the same across every vendor.
   * **Error State** – a bitmask OID (`hrPrinterDetectedErrorState`) decoded into a plain-text list of active conditions, e.g. `Low Toner, Door Open`, or `OK` when nothing is set.
   * **Display** – the printer's own front-panel display text (`prtConsoleDisplayBufferText`), shown verbatim exactly as the device reports it (e.g. `Ready`, `Paper Jam`) - not a code, no mapping needed.
   * **Total Pages** – a proper integer sensor (unit `pages`, state class `total_increasing`) rather than a raw string, so it plays nicely with Home Assistant's statistics/long-term graphs.
   * One **Level** sensor (in **%**) per toner/ink marker, discovered by walking the printer's marker-supplies table (works for single-color and multi-color/CMYK printers alike, however many markers a given model has). A few printers report special negative values here instead of a percentage (`-1`/`-2`/`-3` per RFC 3805) when they can't measure the exact fill level - those are shown as text (`Not Applicable`, `Some Remaining (Unknown Level)`, `Unknown`) instead of a nonsensical negative percentage.
   * One **Status** sensor per cover/door the printer reports (e.g. `Top Cover`, `Front Door`), shown as plain text (`Open`, `Closed`, `Interlock Open`, ...) - discovered by walking the printer's cover table (`prtCoverTable`), so it works for however many covers a given model has.
   * One **Level** sensor per paper tray the printer reports (e.g. `Tray 1`, `Tray 2`, `Manual Feed`), discovered by walking the printer's input-tray table (`prtInputTable`) - the same RFC 3805 sentinel values as toner levels (`-1`/`-2`/`-3`) are shown as text here too.
   * **Max-capacity** sensors (for toner/ink markers or paper trays) are left out by default to keep the entity list lean - add one manually afterwards (see below) if you need it, e.g. `1.3.6.1.2.1.43.11.1.1.8.1.<marker index>` for a marker or `1.3.6.1.2.1.43.8.2.1.9.1.<tray index>` for a tray.

There's no separate standardized "Toner Status" (e.g. Low/Empty/OK per color) OID in the Printer-MIB beyond the Level percentage and the device-wide Error State bits above - a genuinely dynamic per-marker status would require walking the printer's alert table (`prtAlertTable`), whose rows come and go as conditions change, which doesn't fit this integration's fixed-sensor-per-device model. The Level sentinel values and the shared Error State sensor are the closest standardized equivalent.

### Automatic network switch discovery (subnet scan)

1. Choose **Scan the network for network switches**.
2. Enter a subnet (e.g. `192.168.1.0/24`), the SNMP version (`1`/`2c`) and community used by your switches.
3. Home Assistant probes every address in that subnet for support of the standard Bridge-MIB (`dot1dBaseNumPorts`) - this OID only exists on devices that are actually managed switches/bridges, so it's a reliable "is this a switch" check regardless of vendor.
4. Pick which of the found switches to add (all are pre-selected). For each one, a device is created **and its sensors are generated automatically**:
   * Description (`sysDescr`) and Port Count (`dot1dBaseNumPorts`), if supported
   * One **Status** sensor per physical port, shown as plain text (`Up`, `Down`, `Testing`, ...) rather than the raw numeric code, decoded using the standard IF-MIB (`ifOperStatus`) meanings, which are the same across every vendor - discovered by walking the switch's interface table (`ifDescr`), so it works for switches with any number of ports

## ⚙️ Adding sensors manually

1. On the SNMP integration/device, click **Configure**.
2. Choose **Add a sensor** and fill in:
   * **Name** – the sensor's display name.
   * **Community** – the SNMP community string (used for v1/v2c; ignored for v3, which uses the device's user credentials).
   * **Base OID** – the OID to poll, e.g. `1.3.6.1.2.1.43.11.1.1.9.1.1`.
   * **Unit** (optional) – e.g. `%`, shown next to the sensor's value.
3. Repeat for every OID you want to expose. Each sensor is polled every 10 seconds.
4. Use **Remove a sensor** in the same **Configure** menu to delete sensors again.

This works the same way for sensors that were added automatically via network discovery - you can always add more or remove ones you don't need.

All sensors added for a device are grouped under that device in Home Assistant.

## 🔍 YAML configuration

This integration also ships its own copies of the `sensor`, `switch` and `device_tracker` platforms (identical logic to Home Assistant's built-in ones), reachable under `platform: snmp_ui` instead of `platform: snmp`. You only need this if you specifically want your YAML-configured entities managed by this integration rather than the built-in one - for plain YAML use, Home Assistant's built-in `snmp:` platform (`platform: snmp`) is unaffected by installing this integration and works exactly as before.

## Migrating from an earlier version of this integration (domain `snmp`)

Versions of this integration prior to the `snmp_ui` rename used the `snmp` domain, which overrode Home Assistant's built-in SNMP integration. If you're upgrading from one of those versions:

1. Update to this version and restart Home Assistant.
2. Existing config entries created under the old `snmp` domain are not automatically migrated (Home Assistant ties config entries to a domain). Remove them under Settings → Devices & Services and re-add your devices via **SNMP (UI Setup)**.
3. If you had `platform: snmp` in YAML specifically to reach this integration's sensor/switch/device_tracker platforms, change it to `platform: snmp_ui`.

## Note on previously auto-discovered printers

Printers added via network/mDNS discovery *before* Model/Serial Number became device properties (and Max-capacity sensors were dropped from auto-discovery) keep their old sensors as-is - this integration doesn't retroactively rewrite existing config entries. To bring an existing printer in line with the new layout, remove it under Settings → Devices & Services and re-run discovery, or manually remove the now-redundant `Model`/`Serial Number`/`... Max` sensors via **Configure → Remove a sensor**.
