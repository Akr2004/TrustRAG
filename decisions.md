# Technical Decisions

## 001 - Python Environment

Date: 2026-12-03

Decision: Use Python 3.12 with an isolated virtual environment.

Reason: Dependency isolation and reproducibility.

## 002 - ResourceTracker Cleanup Issue

Date: 2026-12-04

Environment:
- Python 3.12.0
- datasets 5.2.0
- multiprocess 0.70.19
- dill 0.4.1

Observation:
ResourceTracker raises an AttributeError during
interpreter shutdown after importing datasets.

Status:
Library imports and sample dataset creation work.
Root cause remains unconfirmed.

Decision:
Continue development and investigate if the issue
affects actual dataset processing.