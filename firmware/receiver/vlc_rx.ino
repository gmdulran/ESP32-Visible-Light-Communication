/*
 * VLC receiver - analogue acquisition bring-up
 * Classic ESP32 example: GPIO34 is ADC1 input-only.
 * Verify pin mapping for the exact ESP32 variant.
 *
 * This sketch prints raw ADC samples. It does NOT decode packets or
 * calculate BER. Use it to inspect signal levels before implementing
 * timed sampling and synchronisation.
 */
#include <Arduino.h>

constexpr uint8_t PHOTODIODE_ADC_PIN = 34;

void setup() {
  Serial.begin(115200);
  analogReadResolution(12);
  // Classic ESP32 ADC attenuation setting; verify API for board core version.
  analogSetPinAttenuation(PHOTODIODE_ADC_PIN, ADC_11db);
}

void loop() {
  const uint16_t sample = analogRead(PHOTODIODE_ADC_PIN);
  Serial.println(sample);
  delayMicroseconds(50); // approximate pacing only; not a precision sampler
}
