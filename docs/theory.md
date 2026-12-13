# VLC Theory and Design Notes

## 1. Optical intensity modulation

In an intensity-modulation/direct-detection (IM/DD) link, the transmitter encodes information in the emitted optical power. The receiver detects the intensity; it does not need to recover the optical carrier phase.

For basic on-off keying (OOK), one binary symbol is represented by one of two light levels:

- bit 1: LED driven to the ON state
- bit 0: LED driven to the OFF state

The optical waveform is therefore a sequence of light pulses. The electrical LED drive must be fast enough for the intended symbol rate.

## 2. Photodetection

A photodiode generates photocurrent in response to incident optical power. A simplified relation is

[
I_{ph}=R_{lambda}P_r
]

where (I_{ph}) is photocurrent in amperes, (R_{lambda}) is responsivity in A/W at the optical wavelength, and (P_r) is received optical power in watts.

The received optical power depends on LED output, distance, beam pattern, receiver area, alignment and obstructions. Ambient light also produces photocurrent and may reduce the available signal headroom.

## 3. Transimpedance amplifier

A photodiode produces current, while a microcontroller ADC measures voltage. A transimpedance amplifier (TIA) converts current to voltage using a feedback resistor.

For an ideal inverting TIA around a reference voltage (V_{ref}), the output change is approximately

[
Delta V_{out}=-I_{in}R_f
]

for the defined positive input-current direction. The actual sign depends on photodiode orientation and current convention. Verify polarity experimentally before fixing the demodulator threshold.

Increasing (R_f) increases voltage sensitivity but usually reduces bandwidth and headroom, and can make saturation from ambient light more likely. A feedback capacitor may be needed for stability; its value must be designed with photodiode capacitance, amplifier input capacitance, parasitics and amplifier characteristics in mind. A simple (1/(2pi R_f C_f)) estimate is not a complete TIA bandwidth/stability calculation.

## 4. Bit rate and sampling

For bit rate (R_b), the bit duration is

[
T_b=rac{1}{R_b}.
]

For example, at 1 kbit/s, (T_b=1) ms. A receiver sampling at 20 ksample/s obtains 20 samples per bit in the ideal timing case. This is an initial sampling target, not a guarantee of correct decoding. The receiver still needs a reliable clock/timing-recovery method.

## 5. Bit error rate

[
BER=rac{N_e}{N_b}
]

where (N_e) is the number of bit mismatches and (N_b) is the number of compared bits. The compared sequences must be aligned and refer to the same payload bits.

If zero errors are seen over (N_b) independent tested bits, the measured ratio is zero, but the underlying BER is not proven to be zero. The approximate 95% upper bound using the rule of three is

[
BER_{upper}approxrac{3}{N_b}.
]

## 6. Manchester coding

Manchester coding represents each data bit with a transition in the middle of the bit period. It can aid clock recovery and avoid long runs without transitions. It uses more transitions and requires a higher signalling bandwidth than uncoded NRZ for the same payload bit rate. The exact mapping convention (for example, 0 = low-to-high) must be documented and used consistently.

## 7. VLC versus Li-Fi

VLC is the broad concept of communicating using visible light. Li-Fi generally refers to a broader wireless networking system using light communication. A simple point-to-point LED/photodiode experiment should be described as a VLC prototype, not as a standards-compliant Li-Fi implementation.

## 8. Experimental variables

- Independent variables: distance, angle, ambient illuminance and bit rate.
- Dependent variables: BER, packet success rate, throughput and received signal amplitude.
- Controlled variables: LED current, LED type, receiver gain, frame format, payload pattern, alignment reference, measurement duration and (where possible) ambient conditions.
