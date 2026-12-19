[![Verification Page](https://img.shields.io/badge/VerificationPage-Live-indigo)](https://BehlurOlderys.github.io/datalogger/)
[![Firmware](https://img.shields.io/endpoint?url=https://gist.githubusercontent.com/BehlurOlderys/49bd5e902218c4c67e64c7b27a1333bd/raw/firmware.json
)](https://github.com/BehlurOlderys/datalogger/actions)
[![Unit Tests](https://img.shields.io/endpoint?url=https://gist.githubusercontent.com/BehlurOlderys/49bd5e902218c4c67e64c7b27a1333bd/raw/ut.json)](https://BehlurOlderys.github.io/datalogger/SVR/#unit-test-execution)
[![MISRA-C:2012](https://img.shields.io/endpoint?url=https://gist.githubusercontent.com/BehlurOlderys/49bd5e902218c4c67e64c7b27a1333bd/raw/misra-badge.json)](https://BehlurOlderys.github.io/datalogger/SVR/#2-static-code-analysis-cppcheck-misra-c)

# Datalogger

This project is a small, low-power flight logger for model rockets. The main idea is to build a compact device that can be powered by a small battery, installed in the rocket, switched on before launch, and then recovered after the flight for data analysis.
The logger is designed to record useful flight information such as acceleration and pressure/altitude, with the goal of reconstructing the rocket’s behavior during ascent and descent. In particular, the data can be used to estimate when parachutes deploy, based on changes in acceleration and barometric altitude.

Requirements traceability and verification processes are implemented in accordance with the principles of ECSS-E-ST-40C.

## Current goals

- very small footprint
- low current consumption
- lightweight battery-powered design
- reliable operation during flight
- simple recovery and post-flight analysis
- traceability and verification in formal way inspired by ECSS standards

## Hardware

The project currently includes:
- EasyEDA PCB design
- STM32-based main microcontroller
- accelerometer
- barometer
- internal memory for saved flight logs

## Software

The project includes:
- STM32 firmware for sensor acquisition and data logging
- a Python helper program for reading saved logs from internal memory

## Status

This project is still under active development. The current repository contains the early foundations of the logger and basic data collection functionality. The design and software are expected to evolve as testing and flight validation progress.

## Purpose

The main purpose is to build a lightweight, practical flight logger that can be used to analyze rocket performance after recovery, especially for identifying critical events like chute deployment during flight.
Secondary purpose is to try following ECSS-E-ST-40C ideas for software development

## Future work
- TODO: SDP, SDD, SVP, ICD, SUM
- improve reliability and power efficiency
- refine logging and data formats
- expand analysis tools
- validate behavior with real-world test flights
- could be expanded to OBC like module with external communication
