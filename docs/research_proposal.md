# Research Proposal

## Proposed title

**Design, Implementation and Performance Analysis of an ESP32-Based Visible Light Communication System**

## Background

Visible light communication (VLC) conveys information by varying the intensity of a visible-light source at a rate that is not intended to be perceived as flicker. A photodetector converts the received optical signal into an electrical signal. A low-cost microcontroller platform provides an accessible environment for implementing and evaluating a basic optical data link.

## Problem statement

A simple VLC link may work under favourable alignment and illumination, but its reliability can change with distance, receiver angle, ambient light and data rate. The prototype must be experimentally characterised rather than judged only by whether an LED appears to blink or a short message is received.

## Aim

To design, implement and experimentally evaluate a low-cost point-to-point VLC prototype using two ESP32 development boards.

## Objectives

1. Design a current-limited LED transmitter and photodiode receiver.
2. Implement OOK transmission and digital recovery.
3. Develop a repeatable method for measuring bit and packet errors.
4. Investigate the effects of distance, orientation, ambient illumination and bit rate.
5. Compare selected line coding/modulation arrangements where time permits.
6. Analyse measured data and identify practical limitations.

## Research questions

- How does separation distance affect received signal amplitude and BER?
- How does angular misalignment affect link reliability?
- How does ambient illumination affect the receiver's noise floor and saturation?
- What is the maximum reliable data rate under each test condition?
- Does Manchester coding improve clock recovery at the cost of throughput or bandwidth?

## Scope

The first implementation is a short-range, line-of-sight laboratory prototype using a white LED, silicon PIN photodiode and ESP32 boards. It is not intended to demonstrate a standards-compliant Li-Fi network, full-duplex communication or internet access.

## Method summary

Build and verify the transmitter and receiver separately, characterise the analogue receiver, establish a low-rate link, validate framing and synchronisation, then run controlled experiments. Change one independent variable at a time and repeat each condition at least three times where practical.

## Expected outputs

- Circuit documentation and firmware
- Experimental protocol and raw measurement files
- BER, packet success and throughput analysis
- Plots with units, uncertainty/limitations and discussion
- A reproducible technical report

No performance outcome is assumed in advance.
