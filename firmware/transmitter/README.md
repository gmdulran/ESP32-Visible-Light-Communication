# Transmitter Firmware

The transmitter sketch is an initial GPIO OOK timing demonstration. It is not yet a complete framed communication protocol and should not be used to claim BER performance.

## Requirements

- Arduino IDE or PlatformIO with the correct ESP32 board package
- Confirmed GPIO25 availability on the actual board
- External transistor LED driver; do not drive the LED load directly from the GPIO

Open `vlc_tx.ino`, select the correct ESP32 board and port, then upload. The sketch transmits a repeating test byte pattern using a configurable bit period. Timing accuracy must be checked with an oscilloscope before using it for experiments.

Next development tasks: preamble and sync word, length field, deterministic PRBS payload, CRC, packet counter, and a hardware-timed output implementation.
