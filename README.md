# ESP32-Based Visible Light Communication (VLC)

**Research project:** Design, implementation and performance analysis of a low-cost ESP32 visible-light communication link.

> **Project status:** Research prototype / under development. The circuit values and firmware in this repository are starting points, not validated final designs. No experimental results are claimed until measurements are recorded and reviewed.

## Overview

This project investigates sending digital data through modulated visible light. An ESP32 transmitter switches a white LED using on-off keying (OOK). A BPW34 photodiode detects the received light; a transimpedance amplifier (TIA) converts its photocurrent into a voltage for a second ESP32 to sample and decode.

The initial research question is:

**How do transmission distance, receiver orientation, ambient illumination and data rate affect the reliability and performance of a low-cost ESP32-based VLC link?**

## System architecture

```text
Digital data -> ESP32 TX -> transistor LED driver -> white LED
                                               |
                                      free-space light
                                               |
ESP32 RX <- ADC <- TIA <- BPW34 photodiode <----+
```

The transmitter and receiver are separate nodes. There is no electrical data connection between them during an optical-link test.

## Initial design targets (not measured results)

| Parameter | Initial target |
|---|---:|
| Modulation | OOK, initially NRZ |
| Starting bit rate | 1 kbit/s |
| Initial test distance | 0.25–1.0 m |
| LED | 5 mm white LED, current-limited |
| Photodetector | BPW34 PIN photodiode |
| Receiver amplifier | TLV9062-based TIA |
| Receiver MCU input | ESP32 ADC1 GPIO34 (classic ESP32) |
| Evaluation | BER, packet success, throughput, received amplitude |

These are experimental starting points. Achievable range and data rate must be established from measurements.

## Hardware

- Two ESP32 development boards
- White LED and BC337 NPN transistor driver
- BPW34 photodiode
- TLV9062 dual operational amplifier (SOIC-8 adapter may be needed)
- Resistors, capacitors, breadboard and jumper wires
- Oscilloscope, multimeter and regulated bench supply

See [hardware/components.md](hardware/components.md), [transmitter design](hardware/transmitter/README.md) and [receiver design](hardware/receiver/README.md).

## Repository guide

- `docs/` — research question, theory, methodology, safety and references
- `hardware/` — provisional circuit notes and component information
- `firmware/` — transmitter and receiver development sketches
- `experiments/` — repeatable test procedures and data templates
- `analysis/` — Python scripts for processing measured CSV data
- `data/raw/` — unmodified measurement records
- `data/processed/` — derived datasets
- `results/` — plots, tables and interpretation
- `media/` — photographs and oscilloscope captures

## Related VLC Presentation

A separate presentation explores VLC-based indoor positioning, including received-signal-strength (RSS), trilateration and fingerprinting. It provides broader VLC context but is not a description of this repository's ESP32 OOK data-communication prototype.

See [presentations/README.md](presentations/README.md) for its scope and file location.

## Research workflow

1. Verify each circuit independently with a current-limited supply.
2. Confirm LED switching and receiver analogue output on the oscilloscope.
3. Establish a stable low-rate optical link in a controlled environment.
4. Define a frame format and validate synchronisation and bit recovery.
5. Record repeated measurements while changing one independent variable.
6. Process raw data with the analysis scripts and report uncertainty/limitations.

## Performance metrics

- **Bit error rate (BER):** erroneous received bits divided by total compared bits.
- **Packet success rate:** valid packets divided by transmitted packets.
- **Throughput:** correctly received payload bits per second.
- **Received amplitude:** measured analogue signal level at the receiver output.

When zero errors are observed in (N) tested bits, do not claim the true BER is zero. A useful approximate 95% upper confidence bound is (3/N) (rule of three).

## Important engineering notes

- Do not connect an LED directly to an ESP32 GPIO without a suitable current-limiting design. Use a transistor driver for the external LED load.
- GPIO34 is ADC1 and input-only on the original ESP32. Other ESP32 variants may have different pin mappings.
- The TIA feedback resistor and capacitor are provisional. Ambient light can saturate the receiver; check the output with an oscilloscope before connecting it to the ADC.
- The photodiode polarity determines the sign of the TIA output. Verify the actual response with a controlled light test.
- Do not connect oscilloscope ground clips to two nominally isolated circuits without checking protective-earth and grounding paths.
- Do not report simulated, calculated or example values as experimental measurements.

## Reproducibility

Keep raw data unchanged. Record the date, hardware revision, firmware commit, instrument settings, distance, alignment, ambient-light level and number of tested bits for every run. Store processed files separately.

## References

See [docs/references.md](docs/references.md) for datasheets and background reading.

## License

This repository is released under the MIT License; see [LICENSE](LICENSE). Third-party datasheets and referenced material remain subject to their own terms.
