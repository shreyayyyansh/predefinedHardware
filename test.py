import serial
import time
from pynput.keyboard import Controller, Key

keyboard = Controller()

SERIAL_PORT = "/dev/tty.usbserial-0001"   # ls /dev/tty.*

BAUD_RATE = 115200

ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1)
time.sleep(2)
print("Serial Connected. Listening...")

# -------------------------
# Helper Functions
# -------------------------
def tap(key):
    keyboard.press(key)
    keyboard.release(key)

MEDIA_PLAY_PAUSE = Key.media_play_pause
MEDIA_NEXT = Key.media_next
MEDIA_PREV = Key.media_previous
VOL_UP = Key.media_volume_up
VOL_DOWN = Key.media_volume_down

# Command
def handle_command(cmd):

    # -------- MEDIA MODE --------
    if cmd == "PLAY_PAUSE":
        tap(MEDIA_PLAY_PAUSE)                     

    elif cmd == "NEXT_TRACK":
        tap(MEDIA_NEXT)                          

    elif cmd == "PREV_TRACK":
        tap(MEDIA_PREV)                          

    # -------- VOLUME MODE --------
    elif cmd == "VOLUME_DOWN":
        tap(VOL_UP)

    elif cmd == "VOLUME_UP":
        tap(VOL_DOWN)

    # -------- MODE SWITCH --------
    elif cmd.startswith("MODE"):
        print(f"Mode Changed → {cmd}")

    else:
        print("Unknown:", cmd)


# -------------------------
# Main Loop
# -------------------------
while True:
    try:
        line = ser.readline().decode().strip()

        if line != "":
            print("Received:", line)
            handle_command(line)

    except KeyboardInterrupt:
        print("\nExiting...")
        break

    except Exception as e:
        print("Error:", e)