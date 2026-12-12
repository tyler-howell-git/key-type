import rtmidi as midi
import time

def on_midi(event, data=None):
    message, delta_time = event
    if len(message) < 3:
        return

    status, note, velocity = message[:3]
    kind = status & 0xF0  # strip the channel number

    if kind == 0x90 and velocity > 0:
        print(f"note on   {note:3d}  velocity {velocity}")
    elif kind == 0x80 or (kind == 0x90 and velocity == 0):
        print(f"note off  {note:3d}")


def main():
    midi_in = midi.MidiIn()
    ports = midi_in.get_ports()

    if not ports:
        print("No MIDI input devices found.")
        return

    for i, name in enumerate(ports):
        print(f"{i}: {name}")

    midi_in.open_port(int(input("Select port: ")))
    midi_in.set_callback(on_midi)
    print("Listening. Press Ctrl+C to quit.")

    try:
        while True:
            time.sleep(0.1)
    except KeyboardInterrupt:
        pass
    finally:
        midi_in.close_port()


if __name__ == "__main__":
    main()