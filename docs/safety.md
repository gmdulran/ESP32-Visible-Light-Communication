# Laboratory Safety and Handling

- Use a regulated, current-limited supply. Set a conservative current limit before powering a new circuit.
- Check LED polarity and series resistance. Do not connect an LED directly across a supply.
- Confirm the BC337 pinout from the exact manufacturer's datasheet; TO-92 lead arrangements are not universal.
- Confirm the TLV9062 package pin numbering and adapter orientation before applying power.
- Never exceed the ESP32 board's permitted supply or GPIO/ADC input voltage. The classic ESP32 ADC input must remain within the board/chip specifications.
- Do not connect a 5 V analogue signal to an ESP32 ADC pin.
- Check TIA output for clipping or oscillation before connecting it to the microcontroller.
- Avoid staring directly into high-intensity LEDs. Use only a low-power indicator LED for initial tests; assess optical safety before increasing optical power.
- Keep exposed conductors short and avoid accidental shorts on breadboards.
- Oscilloscope probe ground clips are commonly earth-referenced. Connecting clips to separate circuits can unintentionally join their grounds. Understand the instrument grounding arrangement before probing.
- Power down before changing wiring. Discharge capacitors where necessary.
- Follow laboratory rules and supervisor instructions.
