# TrustRAG

### Clinical RAG Faithfulness and Hallucination Disaggregation System

## Overview

TrustRAG is a research-oriented clinical Retrieval-Augmented Generation (RAG) system designed to improve the reliability of clinical question answering by distinguishing retrieval failures from generation failures, evaluating answer faithfulness, and calibrating model confidence.

## Key Objectives

- Hybrid retrieval using BM25 and dense embeddings.
- Evidence-grounded answer generation.
- Clinical variable extraction and controlled computation.
- Contrastive hard-negative filtering.
- Retrieval and generation failure attribution.
- Context Utilization Efficiency (CUE).
- Confidence calibration using isotonic regression.
- Selective abstention and human escalation.

## Datasets

- PMC-Patients
- Augmented Clinical Notes
- Custom retrieval and faithfulness evaluation datasets
- Custom confidence calibration datasets

## Planned Technology Stack

Python 3.12, Pandas, NumPy, Sentence Transformers, BM25, ChromaDB, LangChain, LangGraph, Scikit-learn, RAGAS, MLflow, FastAPI, Streamlit and Docker.

## Development Status

- [x] Repository initialization
- [x] Virtual environment setup
- [x] Modular project structure
- [x] Initial dependency installation
- [x] Jupyter notebook configuration
- [ ] Exploratory data analysis
- [ ] Hybrid retrieval engine
- [ ] Grounded generation
- [ ] Clinical extraction and computation
- [ ] Confidence calibration
- [ ] Research evaluation
- [ ] Deployment

## Disclaimer

This project is intended for academic research and experimentation. It is not a clinically validated medical decision-support system.