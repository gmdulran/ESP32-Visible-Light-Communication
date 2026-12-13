# Experimental Methodology

## 1. General procedure

1. Record the hardware revision, firmware version/commit and instrument settings.
2. Verify supply rails and current limits before inserting sensitive components.
3. Test the LED driver without the receiver connected.
4. Test the photodiode/TIA under controlled illumination and observe its output on an oscilloscope.
5. Confirm that the TIA output remains within the ESP32 ADC input range.
6. Establish a short-range link at a low data rate.
7. Validate packet synchronisation and bit comparison using a known test sequence.
8. Run each experiment with one independent variable changed at a time.
9. Repeat each condition at least three times (five is preferable if time permits).
10. Preserve raw records and document anomalies; do not silently discard failed runs.

## 2. Frame and test-data recommendations

A measurement frame should contain a preamble, synchronisation word, payload length, payload and an error-detection field such as CRC-8. The exact bit order, CRC polynomial, initial value and reflection convention must be documented.

Use a deterministic pseudo-random bit sequence (PRBS) or seeded test payload for BER tests. Human-readable text alone is not a sufficient test pattern because its bit distribution may be unrepresentative.

The receiver must align transmitted and received payloads before counting mismatches. Count missing or corrupted packets separately; define how missing payload bits are included in the BER calculation before collecting results.

## 3. Distance experiment

Suggested distances: 0.25, 0.50, 0.75, 1.00, 1.50 and 2.00 m, subject to the laboratory space and ability to maintain alignment.

Keep LED current, transmitter orientation, receiver orientation, data rate, receiver gain and ambient illumination as constant as practical. Record the actual distance between the LED emitting surface and photodiode plane.

## 4. Orientation experiment

Suggested receiver angles: 0°, 15°, 30°, 45° and 60°. Define 0° as the photodiode's active surface normal aligned with the transmitter-to-receiver line. Rotate about a documented axis while keeping distance fixed.

## 5. Ambient-light experiment

Measure illuminance at the receiver using a lux meter if available. Suggested target conditions are 0 (darkened enclosure, not absolute zero), 100, 300, 500 and 1000 lux. These are target test conditions, not guaranteed laboratory levels. Record actual measured lux rather than using room labels such as "bright".

Avoid changing the receiver gain between conditions unless gain is the variable under study.

## 6. Data-rate experiment

Suggested payload bit rates: 1, 2, 5, 10 and 20 kbit/s. These are candidate test points only. First verify that the LED driver, TIA, ADC sampling and timing recovery support each rate. If the link fails, record the failure rather than inventing a result.

## 7. Repeats and controls

Perform at least three independent runs per condition. Keep payload length and bit count consistent where possible. Randomise the order of test conditions if drift or changing room light could bias the results.

## 8. Reporting

For every plotted point, show the number of bits/packets tested and the number of repeats. Use a logarithmic BER axis where appropriate. If no errors occur, show an upper confidence bound or annotate the observation; do not plot a measured BER of zero on a logarithmic axis without explanation.
