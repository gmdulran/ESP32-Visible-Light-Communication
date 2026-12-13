# Receiver Hardware (Provisional)

## Functional blocks

BPW34 photodiode -> TLV9062 transimpedance amplifier -> ESP32 ADC.

## Proposed IC supply and reference

For the TLV9062 SOIC-8 package, confirm pin numbering from the current datasheet before wiring. Typical dual-amplifier pin functions are: pin 1 OUT A, pin 2 IN− A, pin 3 IN+ A, pin 4 V−, pin 5 IN+ B, pin 6 IN− B, pin 7 OUT B, pin 8 V+.

- Pin 8: regulated 3.3 V
- Pin 4: receiver ground
- 100 nF decoupling capacitor close to pins 8 and 4
- 10 kohm / 10 kohm divider from 3.3 V to ground to create a nominal 1.65 V reference
- Decouple the reference node with 10 uF
- Use amplifier B as a voltage follower if a buffered reference is required: pin 5 to divider node; pin 6 connected to pin 7; pin 7 to the TIA non-inverting input (pin 3)

## Photodiode and TIA starting topology

A proposed starting topology is BPW34 cathode at the inverting summing node (pin 2), anode toward receiver ground, and feedback resistor from pin 1 to pin 2. A small feedback capacitor may be placed in parallel only after stability analysis. This arrangement reverse-biases the photodiode around the 1.65 V reference.

**Polarity warning:** The output change sign depends on the photodiode current direction and chosen connection. Verify the output response using a controlled light/dark test. Do not assume the demodulation polarity until measured.

## Gain and bandwidth

Begin with a lower feedback resistance (for example, 10 kohm) to reduce the risk of saturation under room lighting. Higher values such as 47 kohm or 100 kohm may be evaluated after checking the output range and noise.

A proposed 68 pF feedback capacitor is only an experimental candidate, not a validated design value. TIA stability and bandwidth depend on photodiode capacitance, amplifier input capacitance, feedback resistance, parasitic capacitance and layout. Observe the output with an oscilloscope and check for ringing/oscillation.

## ESP32 connection

For a classic ESP32, GPIO34 is an ADC1 input-only pin. Connect TIA output to GPIO34 through a small series protection resistor if desired, and ensure the voltage always remains within the chip/board ADC limits. Confirm ADC pin mapping for the actual board variant.

## Commissioning sequence

1. Power the amplifier from a regulated 3.3 V rail.
2. Verify the reference node is near half-supply.
3. Verify the TIA output is not stuck at either rail in darkness.
4. Illuminate the photodiode and observe output direction and amplitude.
5. Check response and recovery with the oscilloscope.
6. Confirm output never exceeds the ESP32 ADC input range.
7. Only then connect the ADC and develop sampling firmware.

Keep the receiver electrically separate from the transmitter during optical tests. Be careful with earth-referenced oscilloscope probes.
