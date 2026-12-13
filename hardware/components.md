# Apparatus and Materials

## Available laboratory equipment

- Two ESP32 development boards
- Breadboard and jumper wires
- Digital multimeter
- Oscilloscope
- Regulated bench power supply

Confirm the exact ESP32 module/board variant before finalising pin assignments.

## Proposed electronic components

| Component | Quantity | Purpose / notes |
|---|---:|---|
| BPW34 photodiode | 1 | Visible/near-IR sensitive silicon PIN detector |
| TLV9062 dual op-amp | 1 | Receiver TIA and reference buffer; SOIC-8 adapter may be required |
| BC337 NPN transistor | 1 | Low-side LED switching |
| White 5 mm LED | 1 | Optical transmitter; verify datasheet current rating |
| 100 ohm resistor | 1 | Initial LED current limiter; verify actual LED current |
| 1 kohm resistor | 1 | Transistor base resistor |
| 10 kohm resistors | 3 or more | Base pull-down and reference divider |
| 10 kohm / 47 kohm / 100 kohm resistors | as needed | TIA feedback alternatives; begin with lower gain |
| 10 pF / 68 pF capacitors | as needed | Possible TIA compensation options; validate stability experimentally |
| 100 nF ceramic capacitor | 1 | Op-amp supply decoupling |
| 10 uF capacitor | 1 | Reference-node decoupling |
| SOIC-8 to DIP-8 adapter | 1 | If the purchased TLV9062 is SOIC-8 |

## Procurement notes

Prices and stock vary by supplier and date. Obtain quotations locally before purchasing. The values above are a preliminary bill of materials, not a verified shopping cart.

## Important design checks

- Calculate LED current using the actual supply voltage, LED forward voltage and transistor voltage drop.
- Check the transistor's pinout from its own datasheet.
- Confirm the TLV9062 supply range and pinout for the package purchased.
- Select TIA gain and compensation only after considering expected photocurrent, photodiode capacitance, ambient light and required bandwidth.
- Keep a record of actual component markings and tolerances.
