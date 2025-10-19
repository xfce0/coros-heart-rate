import asyncio
from bleak import BleakScanner, BleakClient

HR_UUID = "00002a37-0000-1000-8000-00805f9b34fb"

def handle_heart_rate(_, data: bytearray):
    flags = data[0]
    # распаковываем bpm в зависимости от размера
    hr = data[1] if (flags & 0x01) == 0 else int.from_bytes(data[1:3], byteorder='little')
    print(f"❤️ Пульс: {hr} bpm")

async def main():
    print("🔍 Сканирую BLE‑устройства...")
    # Получаем словарь: address → (BLEDevice, AdvertisementData) с RSSI
    devices = await BleakScanner.discover(timeout=10, return_adv=True)
    target = None
    for addr, (device, adv) in devices.items():
        # имя может быть либо в adv.local_name, либо в device.name
        name = adv.local_name or device.name
        rssi = adv.rssi  # RSSI находится в AdvertisementData [oai_citation:2‡bleak.readthedocs.io](https://bleak.readthedocs.io/en/latest/history.html#:~:text=,1047)
        print(f"{addr} | name={name} | RSSI={rssi}")
        # ищем устройство Coros по имени (учитываем None)
        if name and "COROS" in name.upper():
            target = device

    # если по имени не нашли, подставьте известный MAC‑адрес
    if target is None:
        mac = "EA:AD:62:AA:AC:3D"
        if mac.upper() in devices:
            target = devices[mac.upper()][0]

    if target is None:
        print("⛔ Устройство Coros не найдено.")
        return

    print(f"🔗 Подключаемся к {target.address} ({target.name})…")
    async with BleakClient(target) as client:
        print("✅ Подключено. Подписка на Heart Rate...")
        await client.start_notify(HR_UUID, handle_heart_rate)
        await asyncio.sleep(60)  # слушаем 60 секунд
        await client.stop_notify(HR_UUID)
        print("🛑 Подписка остановлена.")

if __name__ == "__main__":
    asyncio.run(main())
