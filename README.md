# COROS Heart‑Rate Monitor with Python

This repository provides a minimal example of connecting to a COROS HR heart‑rate sensor over Bluetooth Low Energy (BLE) and streaming live heart‑rate data using Python.

## Overview
	•	The coros.py script uses the Bleak library to scan for BLE devices, identify the COROS heart‑rate monitor by name or MAC address, connect to it, and subscribe to the Heart Rate Measurement characteristic (UUID 0x2A37).
	•	Heart‑rate values are printed to the console in real time while the device remains connected.

## Prerequisites
	•	Python 3.9 or higher.
	•	A machine with Bluetooth LE support (macOS, Linux with BlueZ).
	•	Install dependencies:

- pip install bleak

	•	Make sure your COROS HR sensor is powered on and not connected to another device.

## Usage

From the repository directory, run:

python coros.py

The script will:
	1.	Scan for nearby BLE devices and list their MAC addresses, names, and RSSI values.
	2.	Automatically select a device whose name contains “COROS” (or fall back to a configured MAC address).
	3.	Connect to that device.
	4.	Subscribe to the Heart Rate Measurement characteristic and print heart‑rate values for 60 seconds.

Integrating into Your Own Application

To integrate the COROS heart‑rate sensor into your own project, you can reuse and adapt the core logic from coros.py:
	1.	Scan for Devices: Use await BleakScanner.discover(return_adv=True) to scan for BLE devices. Examine each device’s advertisement data to find the target sensor by name or MAC.
	2.	Connect: Use BleakClient(device) to establish a connection.
	3.	Subscribe to Heart‑Rate Characteristic: Once connected, call client.start_notify("00002a37-0000-1000-8000-00805f9b34fb", callback) to receive heart‑rate notifications. The callback function will receive heart‑rate data as a bytearray.
	4.	Process Data: Parse the bytearray in your callback (see handle_heart_rate in the script) and feed the bpm values into your application’s logic (e.g., display, logging, or real‑time analytics).
	5.	Clean Up: When finished, call await client.stop_notify(...) and close the connection.

Because BLE operations in Bleak are asynchronous, ensure your application runs an event loop (e.g., via asyncio.run) or incorporate these functions into your existing async workflow.

For other languages or frameworks (e.g., Node.js or native iOS/Android apps), the same approach applies: use a BLE library to scan for devices, connect to the Heart Rate Service (UUID 0x180D), subscribe to the Heart Rate Measurement characteristic (UUID 0x2A37), and handle incoming bpm data accordingly.
