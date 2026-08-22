import ctypes
import serial
import time
import keyboard

COM_PORT = "COM8"       # Change if your ESP8266 uses another COM port
BAUD_RATE = 9600

VJOY_ID = 1
HID_USAGE_X = 0x30
DLL_PATH = r"C:\Program Files\vJoy\x64\vJoyInterface.dll"

print("Loading vJoy...")

try:
    vjoy = ctypes.WinDLL(DLL_PATH)
    print("vJoy DLL loaded successfully.")
except Exception as e:
    print("ERROR: Could not load vJoy DLL.")
    print(e)
    input("Press Enter to exit...")
    raise SystemExit

vjoy.AcquireVJD.argtypes = [ctypes.c_uint]
vjoy.AcquireVJD.restype = ctypes.c_bool

vjoy.RelinquishVJD.argtypes = [ctypes.c_uint]
vjoy.RelinquishVJD.restype = ctypes.c_bool

vjoy.ResetVJD.argtypes = [ctypes.c_uint]
vjoy.ResetVJD.restype = ctypes.c_bool

vjoy.SetAxis.argtypes = [
    ctypes.c_long,
    ctypes.c_uint,
    ctypes.c_uint
]
vjoy.SetAxis.restype = ctypes.c_bool

print("\nConnecting to ESP8266...")

try:
    ser = serial.Serial(COM_PORT, BAUD_RATE, timeout=1)
    print("ESP8266 connected!")
except Exception as e:
    print("ERROR: Could not connect to ESP8266.")
    print(e)
    input("Press Enter to exit...")
    raise SystemExit

print("\nAcquiring vJoy Device 1...")

if not vjoy.AcquireVJD(VJOY_ID):
    print("ERROR: Could not acquire vJoy Device 1.")
    ser.close()
    input("Press Enter to exit...")
    raise SystemExit

print("vJoy Device 1 acquired!")
vjoy.ResetVJD(VJOY_ID)

print("""
======================================
       ESP8266 STEERING WHEEL
======================================

Steering:
-32767 = LEFT
     0 = CENTER
+32767 = RIGHT

Buttons:
RACE  = W
BRAKE = S

Press CTRL+C to stop.
======================================
""")

race_was_pressed = False
brake_was_pressed = False

try:
    while True:
        line = ser.readline().decode("utf-8", errors="ignore").strip()

        if not line:
            continue

        # Expected: steering,race,brake
        parts = line.split(",")

        if len(parts) != 3:
            continue

        try:
            steering = int(parts[0])
            race_pressed = int(parts[1]) == 1
            brake_pressed = int(parts[2]) == 1
        except ValueError:
            continue

        steering = max(-32767, min(32767, steering))

        # ESP range -> vJoy range
        vjoy_value = int(
            (steering + 32767) * 32767 / 65534
        )
        vjoy_value = max(0, min(32767, vjoy_value))

        vjoy.SetAxis(
            vjoy_value,
            VJOY_ID,
            HID_USAGE_X
        )

        # RACE -> W
        if race_pressed and not race_was_pressed:
            keyboard.press("w")
        elif not race_pressed and race_was_pressed:
            keyboard.release("w")

        race_was_pressed = race_pressed

        # BRAKE -> S
        if brake_pressed and not brake_was_pressed:
            keyboard.press("s")
        elif not brake_pressed and brake_was_pressed:
            keyboard.release("s")

        brake_was_pressed = brake_pressed

        race_text = "PRESSED" if race_pressed else "OFF"
        brake_text = "PRESSED" if brake_pressed else "OFF"

        print(
            f"\rSteering: {steering:+6d} | "
            f"W: {race_text:7s} | "
            f"S: {brake_text:7s}",
            end="",
            flush=True
        )

        time.sleep(0.005)

except KeyboardInterrupt:
    print("\n\nStopping steering wheel...")

finally:
    try:
        keyboard.release("w")
        keyboard.release("s")
    except Exception:
        pass

    try:
        vjoy.SetAxis(16384, VJOY_ID, HID_USAGE_X)
        time.sleep(0.1)
        vjoy.ResetVJD(VJOY_ID)
        vjoy.RelinquishVJD(VJOY_ID)
    except Exception:
        pass

    ser.close()
    print("vJoy released.")
    print("W/S released.")
    print("ESP8266 disconnected.")
