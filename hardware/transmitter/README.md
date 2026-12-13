# Transmitter Hardware (Provisional)

## Functional blocks

ESP32 GPIO -> base resistor -> BC337 NPN switch -> white LED current path.

## Initial wiring proposal

| Connection | Destination |
|---|---|
| ESP32 GPIO25 | 1 kohm resistor, then BC337 base |
| BC337 base | 10 kohm pull-down to emitter/GND |
| BC337 emitter | Transmitter ground |
| BC337 collector | LED cathode |
| LED anode | 100 ohm series resistor, then +5 V |
| ESP32 GND | Common transmitter-side ground |
| 5 V supply GND | Common transmitter-side ground |

Check the exact BC337 lead order against the manufacturer's datasheet. Do not rely on a generic TO-92 drawing.

## Illustrative current calculation

Using illustrative values (V_S=5.0\,V), (V_F=3.1\,V), (V_{CE(sat)}=0.2\,V), and (R=100\,\Omega):

[
I_{LED}\approx\frac{V_S-V_F-V_{CE(sat)}}{R}
=\frac{5.0-3.1-0.2}{100}=0.017\,A
]

This is an estimate, not a measured current. Measure the actual LED current and ensure it is within the LED and transistor ratings.

## Commissioning

1. Disconnect the LED and verify the supply voltage.
2. Check transistor pinout and wiring with power off.
3. Set the bench supply current limit conservatively (for example, 50 mA for initial low-power testing).
4. Run a slow GPIO toggle test and observe collector/LED switching.
5. Measure LED current and inspect the waveform.
6. Only then proceed to higher switching rates.

The transmitter supply ground is shared with the transmitter ESP32. Do not run a data wire from transmitter to receiver during optical-link testing.
