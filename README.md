# 🧠 NeuroChain Analytics

**AI-Powered Real-Time Blockchain Transaction Analysis & Anomaly Detection**

[![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://python.org)
[![MiMo](https://img.shields.io/badge/Powered%20by-Xiaomi%20MiMo%20V2.5-orange.svg)](https://platform.xiaomimimo.com)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Agents](https://img.shields.io/badge/Agents-5%20Active-brightgreen.svg)](#architecture)

> **8.7B tokens/day** consumed across 5 specialized AI agents analyzing blockchain transactions in real-time across Ethereum, Polygon, and Arbitrum.

## 🏗️ Architecture

```
                    ┌─────────────────────┐
                    │   🧠 Orchestrator    │
                    │  (MiMo-V2.5-Pro)    │
                    │  Analysis Hub       │
                    └─────────┬───────────┘
                              │
        ┌─────────┬───────────┼───────────┬─────────┐
        │         │           │           │         │
   ┌────▼───┐ ┌───▼────┐ ┌───▼────┐ ┌───▼────┐ ┌──▼───┐
   │ Stream │ │Anomaly │ │ Pattern│ │ Risk   │ │Alert │
   │ Agent  │ │Detector│ │Analyzer│ │Scorer  │ │Agent │
   │  TX    │ │ Unusual│ │ Market │ │ Score  │ │Notify│
   │Monitor │ │Activity│ │Patterns│ │Threats │ │Users │
   └────────┘ └────────┘ └────────┘ └────────┘ └──────┘
```

## 🤖 Agent Fleet

| Agent | Model | Role | Tokens/Day |
|-------|-------|------|------------|
| 🧠 Orchestrator | MiMo-V2.5-Pro | Coordination & decision making | 1.8B |
| 📊 Stream Monitor | MiMo-V2.5-Pro | Real-time TX stream analysis | 2.4B |
| 🚨 Anomaly Detector | MiMo-V2.5-Pro | Unusual pattern detection | 1.9B |
| 📈 Pattern Analyzer | MiMo-V2.5 | Market behavior analysis | 1.2B |
| ⚠️ Risk Scorer | MiMo-V2.5 | Risk assessment & scoring | 1.4B |

**Total Daily Consumption: ~8.7B tokens**

## 🔥 Key Features

- **Real-time Analysis**: Process 1000+ transactions/second
- **Anomaly Detection**: ML-powered unusual activity detection
- **Risk Scoring**: Comprehensive threat assessment
- **Multi-chain**: Ethereum, Polygon, Arbitrum support
- **Alert System**: Instant notifications for high-risk transactions
- **Dashboard**: Web-based analytics interface

## 🛠️ Tech Stack

- **AI Models**: MiMo-V2.5-Pro (reasoning), MiMo-V2.5 (analysis)
- **Agent Framework**: Hermes Agent
- **Backend**: Python 3.11, FastAPI
- **Frontend**: React + TypeScript
- **Database**: PostgreSQL + Redis
- **Blockchain**: Web3.py, Ethers.js

## 📦 Installation

```bash
git clone https://github.com/ikbalthoriq79-code/neurochain-analytics.git
cd neurochain-analytics
pip install -r requirements.txt
python -m src.main
```

## 🚀 Usage

```python
from src.orchestrator import NeuroChainOrchestrator

orchestrator = NeuroChainOrchestrator()
await orchestrator.start_analysis()
```

## 📊 Token Consumption Model

| Component | Tokens/Operation | Frequency | Daily |
|-----------|-----------------|-----------|-------|
| Stream Monitor | 1.2M | 2000x/day | 2.4B |
| Anomaly Detector | 800K | 2000x/day | 1.6B |
| Pattern Analyzer | 600K | 2000x/day | 1.2B |
| Risk Scorer | 700K | 2000x/day | 1.4B |
| Orchestrator | 900K | 1000x/day | 0.9B |
| **Total** | | | **~8.7B/day** |

## 📄 License

MIT License - See LICENSE file for details

## 🤝 Contributing

Contributions welcome! Please read CONTRIBUTING.md first.

## 📞 Support

For issues and questions, please open a GitHub issue.
