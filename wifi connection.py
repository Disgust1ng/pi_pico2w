import network
import time
import machine

led = machine.Pin("LED", machine.Pin.OUT)

SSID = "YOUR_SSID"
PASSWORD = "YOUR_PASSWORD"

def blink(n, on=0.12, off=0.12):
    for _ in range(n):
        led.on(); time.sleep(on)
        led.off(); time.sleep(off)

wlan = network.WLAN(network.STA_IF)
wlan.active(True)

print("\n--- Wi-Fi Diagnostic ---")
print("Active:", wlan.active())
print("Initial status:", wlan.status())

print("Connecting to:", SSID)
wlan.connect(SSID, PASSWORD)

for i in range(30):  # ~15 seconds
    st = wlan.status()
    print("t=", i, "status=", st, "connected=", wlan.isconnected())
    led.toggle()
    time.sleep(0.5)
    if wlan.isconnected():
        break

if wlan.isconnected():
    print("✅ CONNECTED:", wlan.ifconfig())
    blink(6)
else:
    print("❌ FAILED. Final status:", wlan.status())
    # Keep LED showing failure
    while True:
        led.on(); time.sleep(0.8)
        led.off(); time.sleep(0.2)
