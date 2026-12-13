/*
 * VLC transmitter - initial OOK timing demonstration
 * Board: verify exact ESP32 variant before selecting pins.
 * GPIO25 drives a BC337 base resistor, not the LED directly.
 *
 * This is a bring-up sketch, not a validated BER test transmitter.
 */
#include <Arduino.h>

constexpr uint8_t LED_SWITCH_PIN = 25;
constexpr uint32_t BIT_RATE = 1000; // initial target: 1 kbit/s
constexpr uint32_t BIT_PERIOD_US = 1000000UL / BIT_RATE;

// Repeating pattern for oscilloscope and receiver bring-up.
// Replace with framed PRBS data for quantitative BER experiments.
const uint8_t testPattern[] = {0xAA, 0x55, 0xF0, 0x0F};

void sendBit(bool bitValue) {
  digitalWrite(LED_SWITCH_PIN, bitValue ? HIGH : LOW);
  delayMicroseconds(BIT_PERIOD_US);
}

void setup() {
  pinMode(LED_SWITCH_PIN, OUTPUT);
  digitalWrite(LED_SWITCH_PIN, LOW);
}

void loop() {
  for (size_t i = 0; i < sizeof(testPattern); ++i) {
    for (int bit = 7; bit >= 0; --bit) {
      sendBit((testPattern[i] >> bit) & 0x01);
    }
  }
  digitalWrite(LED_SWITCH_PIN, LOW);
  delay(100);
}
