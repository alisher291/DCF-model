# DCF Valuation Model in Python

*A comprehensive Discounted Cash Flow (DCF) valuation model with multi-phase growth projections and Monte Carlo simulation.*

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)

## Overview

This project implements a professional-grade **Discounted Cash Flow (DCF)** valuation model based on corporate finance principles (heavily inspired by Aswath Damodaran’s valuation framework).

It supports:
- **Three-stage growth model** (High growth → Transition → Stable growth)
- **Dynamic convergence** of margins, growth rates, beta, cost of capital, etc.
- **Monte Carlo Simulation** for uncertainty analysis and probability distribution of intrinsic value
- Detailed year-by-year projections of FCFF, ROIC, reinvestment, and returns

## Features

- Multi-phase revenue growth projection
- Operating margin convergence
- Beta and cost of capital convergence
- Sales-to-Capital ratio dynamics
- Tax rate normalization
- Terminal value calculation with excess returns option
- Full Monte Carlo simulation with correlation support
- Rich visualizations (Plotly)

## Installation

```bash
git clone https://github.com/yourusername/dcf-valuation-model.git
cd dcf-valuation-model

# Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate    # On Windows: venv\Scripts\activate

pip install -r requirements.txt
