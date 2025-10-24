"""
PDF Orchestrator Agent - Coordinates all PDF processing agents
"""
import os
from typing import Dict, List, Optional
from pathlib import Path
from dataclasses import dataclass, asdict
import json

from .pdf_reader_agent import PDFReaderAgent, PDFContent
from .pdf_analyzer_agent import PDFAnalyzerAgent, PDFAnalysis
from .pdf_summarizer_agent import PDFSummarizerAgent, PDFSummary


@dataclass
class PDFProcessingResult:
    """Complete processing result for a PDF"""
    file_path: str
    success: bool
    content: Optional[PDFContent] = None
    analysis: Optional[PDFAnalysis] = None
    summary: Optional[PDFSummary] = None
    error: Optional[str] = None


class PDFOrchestratorAgent:
    """
    Main orchestrator agent that coordinates all PDF processing agents.
    This agent manages the workflow and delegates tasks to specialized agents.
    """

    def __init__(self, name: str = "PDFOrchestratorAgent"):
        self.name = name
        self.reader_agent = PDFReaderAgent()
        self.analyzer_agent = PDFAnalyzerAgent()
        self.summarizer_agent = PDFSummarizerAgent()

        print(f"[{self.name}] Initialized with 3 specialized agents:")
        print(f"  - {self.reader_agent.name}")
        print(f"  - {self.analyzer_agent.name}")
        print(f"  - {self.summarizer_agent.name}")

    def process_pdf(
        self,
        file_path: str,
        analyze: bool = True,
        summarize: bool = True,
        num_summary_sentences: int = 5
    ) -> PDFProcessingResult:
        """
        Process a PDF file with all available agents

        Args:
            file_path: Path to PDF file
            analyze: Whether to perform content analysis
            summarize: Whether to create summary
            num_summary_sentences: Number of key sentences in summary

        Returns:
            PDFProcessingResult containing all processing outputs
        """
        print(f"\n[{self.name}] Starting PDF processing pipeline for: {file_path}")
        print("=" * 80)

        # Step 1: Read PDF
        print(f"\n[{self.name}] Step 1: Reading PDF...")
        content = self.reader_agent.read_pdf(file_path)

        if content is None:
            return PDFProcessingResult(
                file_path=file_path,
                success=False,
                error="Failed to read PDF file"
            )

        # Step 2: Analyze PDF (optional)
        analysis = None
        if analyze:
            print(f"\n[{self.name}] Step 2: Analyzing PDF content...")
            try:
                analysis = self.analyzer_agent.analyze(content)
                print(f"[{self.name}] Analysis completed successfully")
            except Exception as e:
                print(f"[{self.name}] Warning: Analysis failed - {str(e)}")

        # Step 3: Summarize PDF (optional)
        summary = None
        if summarize:
            print(f"\n[{self.name}] Step 3: Creating PDF summary...")
            try:
                summary = self.summarizer_agent.summarize(content, num_summary_sentences)
                print(f"[{self.name}] Summary created successfully")
            except Exception as e:
                print(f"[{self.name}] Warning: Summarization failed - {str(e)}")

        print(f"\n[{self.name}] Processing complete!")
        print("=" * 80)

        return PDFProcessingResult(
            file_path=file_path,
            success=True,
            content=content,
            analysis=analysis,
            summary=summary
        )

    def process_multiple_pdfs(
        self,
        file_paths: List[str],
        analyze: bool = True,
        summarize: bool = True
    ) -> List[PDFProcessingResult]:
        """
        Process multiple PDF files

        Args:
            file_paths: List of paths to PDF files
            analyze: Whether to perform content analysis
            summarize: Whether to create summary

        Returns:
            List of PDFProcessingResult objects
        """
        print(f"\n[{self.name}] Processing {len(file_paths)} PDF files...")

        results = []
        for i, file_path in enumerate(file_paths, 1):
            print(f"\n[{self.name}] Processing file {i}/{len(file_paths)}")
            result = self.process_pdf(file_path, analyze, summarize)
            results.append(result)

        # Summary statistics
        successful = sum(1 for r in results if r.success)
        print(f"\n[{self.name}] Batch processing complete:")
        print(f"  - Total files: {len(file_paths)}")
        print(f"  - Successful: {successful}")
        print(f"  - Failed: {len(file_paths) - successful}")

        return results

    def process_directory(
        self,
        directory_path: str,
        recursive: bool = False,
        analyze: bool = True,
        summarize: bool = True
    ) -> List[PDFProcessingResult]:
        """
        Process all PDF files in a directory

        Args:
            directory_path: Path to directory
            recursive: Whether to search subdirectories
            analyze: Whether to perform content analysis
            summarize: Whether to create summary

        Returns:
            List of PDFProcessingResult objects
        """
        print(f"\n[{self.name}] Scanning directory: {directory_path}")

        if not os.path.exists(directory_path):
            print(f"[{self.name}] Error: Directory not found")
            return []

        # Find all PDF files
        if recursive:
            pdf_files = list(Path(directory_path).rglob("*.pdf"))
        else:
            pdf_files = list(Path(directory_path).glob("*.pdf"))

        pdf_paths = [str(f) for f in pdf_files]

        print(f"[{self.name}] Found {len(pdf_paths)} PDF files")

        if not pdf_paths:
            print(f"[{self.name}] No PDF files found")
            return []

        return self.process_multiple_pdfs(pdf_paths, analyze, summarize)

    def search_across_pdfs(
        self,
        query: str,
        pdf_paths: List[str],
        case_sensitive: bool = False
    ) -> Dict[str, List[Dict]]:
        """
        Search for text across multiple PDFs

        Args:
            query: Search query
            pdf_paths: List of PDF file paths
            case_sensitive: Whether search is case sensitive

        Returns:
            Dictionary mapping file paths to search results
        """
        print(f"\n[{self.name}] Searching for '{query}' across {len(pdf_paths)} PDFs...")

        results = {}
        total_matches = 0

        for pdf_path in pdf_paths:
            content = self.reader_agent.read_pdf(pdf_path)
            if content:
                matches = self.reader_agent.search_text(content, query, case_sensitive)
                if matches:
                    results[pdf_path] = matches
                    total_matches += len(matches)

        print(f"[{self.name}] Search complete: {total_matches} matches in {len(results)} files")
        return results

    def generate_report(self, result: PDFProcessingResult, output_path: Optional[str] = None) -> str:
        """
        Generate a comprehensive report for a PDF processing result

        Args:
            result: PDFProcessingResult object
            output_path: Optional path to save report to file

        Returns:
            Report as string
        """
        if not result.success:
            return f"Processing failed for {result.file_path}: {result.error}"

        report_parts = []

        # Header
        report_parts.append("=" * 80)
        report_parts.append(f"PDF PROCESSING REPORT")
        report_parts.append("=" * 80)
        report_parts.append(f"\nFile: {result.file_path}")

        # Content info
        if result.content:
            report_parts.append(f"\nDocument Information:")
            report_parts.append(f"  - Pages: {result.content.num_pages}")
            report_parts.append(f"  - Total Characters: {result.content.total_chars}")
            if result.content.metadata:
                report_parts.append(f"  - Title: {result.content.metadata.get('title', 'N/A')}")
                report_parts.append(f"  - Author: {result.content.metadata.get('author', 'N/A')}")

        # Analysis
        if result.analysis:
            report_parts.append("\n" + "=" * 80)
            report_parts.append("CONTENT ANALYSIS")
            report_parts.append("=" * 80)
            report_parts.append(self.analyzer_agent.get_summary_stats(result.analysis))

        # Summary
        if result.summary:
            report_parts.append("\n" + "=" * 80)
            report_parts.append("DOCUMENT SUMMARY")
            report_parts.append("=" * 80)
            report_parts.append(self.summarizer_agent.create_report(result.summary))

        report = "\n".join(report_parts)

        # Save to file if requested
        if output_path:
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(report)
            print(f"[{self.name}] Report saved to: {output_path}")

        return report

    def export_to_json(self, result: PDFProcessingResult, output_path: str):
        """
        Export processing result to JSON format

        Args:
            result: PDFProcessingResult object
            output_path: Path to save JSON file
        """
        # Create serializable dictionary
        data = {
            'file_path': result.file_path,
            'success': result.success,
            'error': result.error,
            'content': {
                'num_pages': result.content.num_pages if result.content else None,
                'total_chars': result.content.total_chars if result.content else None,
                'metadata': result.content.metadata if result.content else None,
            } if result.content else None,
            'analysis': {
                'word_count': result.analysis.word_count if result.analysis else None,
                'unique_words': result.analysis.unique_words if result.analysis else None,
                'top_keywords': result.analysis.top_keywords if result.analysis else None,
                'sections': result.analysis.sections if result.analysis else None,
                'urls': result.analysis.urls if result.analysis else None,
                'emails': result.analysis.emails if result.analysis else None,
            } if result.analysis else None,
            'summary': {
                'title': result.summary.title if result.summary else None,
                'main_topics': result.summary.main_topics if result.summary else None,
                'key_sentences': result.summary.key_sentences if result.summary else None,
                'abstract': result.summary.abstract if result.summary else None,
            } if result.summary else None
        }

        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

        print(f"[{self.name}] Data exported to JSON: {output_path}")

    def get_agent_status(self) -> Dict[str, str]:
        """Get status of all agents"""
        return {
            'orchestrator': self.name,
            'reader': self.reader_agent.name,
            'analyzer': self.analyzer_agent.name,
            'summarizer': self.summarizer_agent.name,
            'status': 'All agents operational'
        }
