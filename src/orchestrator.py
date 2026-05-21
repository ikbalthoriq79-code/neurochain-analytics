"""
NeuroChain Orchestrator - Main coordination hub
"""
import asyncio
from typing import List, Dict, Any
from src.agents.stream_monitor import StreamMonitorAgent
from src.agents.anomaly_detector import AnomalyDetectorAgent
from src.agents.pattern_analyzer import PatternAnalyzerAgent
from src.agents.risk_scorer import RiskScorerAgent
from src.agents.alert_agent import AlertAgent

class NeuroChainOrchestrator:
    """Main orchestrator for NeuroChain analytics"""
    
    def __init__(self):
        self.stream_monitor = StreamMonitorAgent()
        self.anomaly_detector = AnomalyDetectorAgent()
        self.pattern_analyzer = PatternAnalyzerAgent()
        self.risk_scorer = RiskScorerAgent()
        self.alert_agent = AlertAgent()
        self.running = False
        
    async def start_analysis(self):
        """Start real-time blockchain analysis"""
        self.running = True
        print("🚀 NeuroChain Orchestrator started")
        
        tasks = [
            self.stream_monitor.monitor_transactions(),
            self.anomaly_detector.detect_anomalies(),
            self.pattern_analyzer.analyze_patterns(),
            self.risk_scorer.score_risks(),
            self.alert_agent.send_alerts()
        ]
        
        await asyncio.gather(*tasks)
    
    async def stop_analysis(self):
        """Stop analysis"""
        self.running = False
        print("⏹️ NeuroChain Orchestrator stopped")
    
    async def get_status(self) -> Dict[str, Any]:
        """Get current status"""
        return {
            "status": "running" if self.running else "stopped",
            "agents": {
                "stream_monitor": self.stream_monitor.status(),
                "anomaly_detector": self.anomaly_detector.status(),
                "pattern_analyzer": self.pattern_analyzer.status(),
                "risk_scorer": self.risk_scorer.status(),
                "alert_agent": self.alert_agent.status()
            }
        }
