"""
PDF AI Agents System
====================

A multi-agent system for reading, analyzing, and summarizing PDF documents.

Available Agents:
- PDFReaderAgent: Extracts text and metadata from PDFs
- PDFAnalyzerAgent: Analyzes content structure and extracts insights
- PDFSummarizerAgent: Creates summaries and key information extraction
- PDFOrchestratorAgent: Coordinates all agents for complete PDF processing

Usage:
    from pdf_agents import PDFOrchestratorAgent

    orchestrator = PDFOrchestratorAgent()
    result = orchestrator.process_pdf("document.pdf")
    report = orchestrator.generate_report(result)
    print(report)
"""

from .pdf_reader_agent import PDFReaderAgent, PDFContent
from .pdf_analyzer_agent import PDFAnalyzerAgent, PDFAnalysis
from .pdf_summarizer_agent import PDFSummarizerAgent, PDFSummary
from .pdf_orchestrator_agent import PDFOrchestratorAgent, PDFProcessingResult

__version__ = "1.0.0"
__all__ = [
    "PDFReaderAgent",
    "PDFContent",
    "PDFAnalyzerAgent",
    "PDFAnalysis",
    "PDFSummarizerAgent",
    "PDFSummary",
    "PDFOrchestratorAgent",
    "PDFProcessingResult",
]
