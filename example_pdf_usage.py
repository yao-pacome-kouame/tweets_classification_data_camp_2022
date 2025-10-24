#!/usr/bin/env python3
"""
Example usage of the PDF AI Agents system

This script demonstrates how to use the multi-agent system to process PDF files.
"""

import sys
import os
from pathlib import Path

# Add the pdf_agents directory to the path
sys.path.insert(0, os.path.dirname(__file__))

from pdf_agents import PDFOrchestratorAgent


def example_1_process_single_pdf():
    """Example 1: Process a single PDF file"""
    print("\n" + "=" * 80)
    print("EXAMPLE 1: Processing a single PDF file")
    print("=" * 80)

    # Create the orchestrator
    orchestrator = PDFOrchestratorAgent()

    # Process a PDF file (replace with your PDF path)
    pdf_path = "example.pdf"

    if not os.path.exists(pdf_path):
        print(f"\nNote: {pdf_path} not found. Please provide a valid PDF path.")
        print("You can modify this script to point to your PDF files.")
        return

    # Process the PDF with full analysis and summarization
    result = orchestrator.process_pdf(
        pdf_path,
        analyze=True,
        summarize=True,
        num_summary_sentences=5
    )

    # Generate and print report
    if result.success:
        report = orchestrator.generate_report(result)
        print(report)

        # Optionally save report to file
        # orchestrator.generate_report(result, output_path="report.txt")

        # Optionally export to JSON
        # orchestrator.export_to_json(result, "result.json")
    else:
        print(f"Failed to process PDF: {result.error}")


def example_2_process_directory():
    """Example 2: Process all PDFs in a directory"""
    print("\n" + "=" * 80)
    print("EXAMPLE 2: Processing all PDFs in a directory")
    print("=" * 80)

    orchestrator = PDFOrchestratorAgent()

    # Process all PDFs in a directory
    directory = "./pdfs"

    if not os.path.exists(directory):
        print(f"\nNote: Directory {directory} not found.")
        print("Create a 'pdfs' directory and add some PDF files to test this example.")
        return

    results = orchestrator.process_directory(
        directory,
        recursive=True,  # Search subdirectories
        analyze=True,
        summarize=True
    )

    # Print summary for each PDF
    for result in results:
        if result.success:
            print(f"\n{'=' * 80}")
            print(f"File: {Path(result.file_path).name}")
            print(f"Pages: {result.content.num_pages}")
            print(f"Words: {result.analysis.word_count if result.analysis else 'N/A'}")
            if result.summary:
                print(f"\nAbstract: {result.summary.abstract}")
        else:
            print(f"\nFailed: {result.file_path} - {result.error}")


def example_3_search_pdfs():
    """Example 3: Search for text across multiple PDFs"""
    print("\n" + "=" * 80)
    print("EXAMPLE 3: Searching across multiple PDFs")
    print("=" * 80)

    orchestrator = PDFOrchestratorAgent()

    # List of PDF files to search
    pdf_files = [
        "example1.pdf",
        "example2.pdf",
        "example3.pdf"
    ]

    # Filter to existing files
    existing_files = [f for f in pdf_files if os.path.exists(f)]

    if not existing_files:
        print("\nNote: No PDF files found for search example.")
        print("Add some PDF files to test the search functionality.")
        return

    # Search for a term
    search_query = "machine learning"

    results = orchestrator.search_across_pdfs(
        query=search_query,
        pdf_paths=existing_files,
        case_sensitive=False
    )

    # Print results
    print(f"\nSearch results for '{search_query}':")
    for file_path, matches in results.items():
        print(f"\n{Path(file_path).name}: {len(matches)} matches")
        for i, match in enumerate(matches[:3], 1):  # Show first 3 matches
            print(f"  {i}. Page {match['page_num']}: ...{match['context']}...")


def example_4_extract_specific_info():
    """Example 4: Extract specific information from PDF"""
    print("\n" + "=" * 80)
    print("EXAMPLE 4: Extracting specific information")
    print("=" * 80)

    orchestrator = PDFOrchestratorAgent()

    pdf_path = "example.pdf"

    if not os.path.exists(pdf_path):
        print(f"\nNote: {pdf_path} not found.")
        return

    # Read the PDF
    content = orchestrator.reader_agent.read_pdf(pdf_path)

    if content:
        # Extract specific information
        key_info = orchestrator.summarizer_agent.extract_key_information(content)

        print("\nExtracted Information:")
        print(f"\nDates found: {len(key_info['dates'])}")
        for date in key_info['dates'][:5]:
            print(f"  - {date}")

        print(f"\nNames found: {len(key_info['names'])}")
        for name in key_info['names'][:5]:
            print(f"  - {name}")

        print(f"\nOrganizations found: {len(key_info['organizations'])}")
        for org in key_info['organizations'][:5]:
            print(f"  - {org}")


def example_5_custom_workflow():
    """Example 5: Custom workflow using individual agents"""
    print("\n" + "=" * 80)
    print("EXAMPLE 5: Custom workflow with individual agents")
    print("=" * 80)

    # Import individual agents
    from pdf_agents import PDFReaderAgent, PDFAnalyzerAgent, PDFSummarizerAgent

    pdf_path = "example.pdf"

    if not os.path.exists(pdf_path):
        print(f"\nNote: {pdf_path} not found.")
        return

    # Step 1: Read the PDF
    reader = PDFReaderAgent()
    content = reader.read_pdf(pdf_path)

    if not content:
        print("Failed to read PDF")
        return

    # Step 2: Get text from specific pages
    print("\nReading specific pages...")
    page_1_text = reader.get_page_text(content, 1)
    print(f"Page 1 preview: {page_1_text[:200]}...")

    # Step 3: Analyze only
    print("\nAnalyzing content...")
    analyzer = PDFAnalyzerAgent()
    analysis = analyzer.analyze(content)

    print(f"\nTop 10 keywords:")
    for word, count in analysis.top_keywords[:10]:
        print(f"  - {word}: {count}")

    # Step 4: Create summary
    print("\nCreating summary...")
    summarizer = PDFSummarizerAgent()
    summary = summarizer.summarize(content, num_sentences=3)

    print(f"\nDocument Title: {summary.title}")
    print(f"\nKey sentences:")
    for i, sentence in enumerate(summary.key_sentences, 1):
        print(f"  {i}. {sentence}")


def main():
    """Main function to run examples"""
    print("\n" + "=" * 80)
    print("PDF AI AGENTS - USAGE EXAMPLES")
    print("=" * 80)

    print("\nAvailable examples:")
    print("  1. Process a single PDF file")
    print("  2. Process all PDFs in a directory")
    print("  3. Search across multiple PDFs")
    print("  4. Extract specific information (dates, names, etc.)")
    print("  5. Custom workflow with individual agents")

    # Run examples (comment out the ones you don't want to run)
    try:
        example_1_process_single_pdf()
        # example_2_process_directory()
        # example_3_search_pdfs()
        # example_4_extract_specific_info()
        # example_5_custom_workflow()
    except Exception as e:
        print(f"\nError running examples: {str(e)}")
        print("\nMake sure you have PyPDF2 installed: pip install PyPDF2")

    print("\n" + "=" * 80)
    print("Examples complete!")
    print("=" * 80)


if __name__ == "__main__":
    main()
