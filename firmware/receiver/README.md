# Receiver Firmware

The receiver folder contains an ADC acquisition starting point. Reliable decoding requires synchronisation, bit timing recovery, frame validation and comparison with the known transmitted payload. Those features are not represented as completed in this initial scaffold.

For the classic ESP32, GPIO34 is ADC1 and input-only. Confirm the pin and ADC behaviour for the exact board/module. Prefer a timer-driven or continuous ADC acquisition method for timing-sensitive experiments; a casual loop around analogRead() does not guarantee uniform sample timing.
