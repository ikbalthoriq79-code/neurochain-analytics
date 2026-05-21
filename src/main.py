"""
NeuroChain Analytics - Main entry point
"""
import asyncio
from src.orchestrator import NeuroChainOrchestrator

async def main():
    orchestrator = NeuroChainOrchestrator()
    try:
        await orchestrator.start_analysis()
    except KeyboardInterrupt:
        await orchestrator.stop_analysis()

if __name__ == "__main__":
    asyncio.run(main())
