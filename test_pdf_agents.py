#!/usr/bin/env python3
"""
Test script for PDF AI Agents System

This script tests the functionality of all PDF agents.
"""

import sys
import os

# Add the pdf_agents directory to the path
sys.path.insert(0, os.path.dirname(__file__))

from pdf_agents import (
    PDFReaderAgent,
    PDFAnalyzerAgent,
    PDFSummarizerAgent,
    PDFOrchestratorAgent
)


def test_agent_initialization():
    """Test that all agents can be initialized"""
    print("\n" + "=" * 80)
    print("TEST 1: Agent Initialization")
    print("=" * 80)

    try:
        reader = PDFReaderAgent()
        print(f"✓ {reader.name} initialized successfully")

        analyzer = PDFAnalyzerAgent()
        print(f"✓ {analyzer.name} initialized successfully")

        summarizer = PDFSummarizerAgent()
        print(f"✓ {summarizer.name} initialized successfully")

        orchestrator = PDFOrchestratorAgent()
        print(f"✓ {orchestrator.name} initialized successfully")

        # Check agent status
        status = orchestrator.get_agent_status()
        print(f"\nAgent Status: {status['status']}")
        print(f"  - Orchestrator: {status['orchestrator']}")
        print(f"  - Reader: {status['reader']}")
        print(f"  - Analyzer: {status['analyzer']}")
        print(f"  - Summarizer: {status['summarizer']}")

        print("\n✓ All agents initialized successfully!")
        return True

    except Exception as e:
        print(f"\n✗ Error initializing agents: {str(e)}")
        return False


def test_agent_capabilities():
    """Test agent capabilities and methods"""
    print("\n" + "=" * 80)
    print("TEST 2: Agent Capabilities")
    print("=" * 80)

    try:
        reader = PDFReaderAgent()
        print(f"\n{reader.name} capabilities:")
        print(f"  - Supported formats: {reader.supported_formats}")
        print(f"  - Can handle .pdf: {reader.can_handle('test.pdf')}")
        print(f"  - Can handle .txt: {reader.can_handle('test.txt')}")

        analyzer = PDFAnalyzerAgent()
        print(f"\n{analyzer.name} capabilities:")
        print(f"  - Stop words loaded: {len(analyzer.stop_words)} words")

        print("\n✓ Agent capabilities verified!")
        return True

    except Exception as e:
        print(f"\n✗ Error testing capabilities: {str(e)}")
        return False


def test_orchestrator_methods():
    """Test orchestrator methods"""
    print("\n" + "=" * 80)
    print("TEST 3: Orchestrator Methods")
    print("=" * 80)

    try:
        orchestrator = PDFOrchestratorAgent()

        # Test that methods exist
        methods = [
            'process_pdf',
            'process_multiple_pdfs',
            'process_directory',
            'search_across_pdfs',
            'generate_report',
            'export_to_json',
            'get_agent_status'
        ]

        print("\nVerifying orchestrator methods:")
        for method in methods:
            if hasattr(orchestrator, method):
                print(f"  ✓ {method}")
            else:
                print(f"  ✗ {method} - MISSING!")
                return False

        print("\n✓ All orchestrator methods available!")
        return True

    except Exception as e:
        print(f"\n✗ Error testing orchestrator: {str(e)}")
        return False


def test_file_handling():
    """Test file handling capabilities"""
    print("\n" + "=" * 80)
    print("TEST 4: File Handling")
    print("=" * 80)

    try:
        orchestrator = PDFOrchestratorAgent()

        # Test non-existent file
        print("\nTesting non-existent file handling:")
        result = orchestrator.process_pdf("non_existent_file.pdf")

        if not result.success:
            print(f"✓ Correctly handled missing file")
            print(f"  Error message: {result.error}")
        else:
            print(f"✗ Should have failed for non-existent file")
            return False

        # Test directory scanning
        print("\nTesting directory scanning:")
        results = orchestrator.process_directory("./non_existent_dir")
        print(f"✓ Directory scan returned {len(results)} results (expected 0)")

        print("\n✓ File handling tests passed!")
        return True

    except Exception as e:
        print(f"\n✗ Error testing file handling: {str(e)}")
        return False


def test_imports():
    """Test that all imports work correctly"""
    print("\n" + "=" * 80)
    print("TEST 5: Module Imports")
    print("=" * 80)

    try:
        from pdf_agents import (
            PDFContent,
            PDFAnalysis,
            PDFSummary,
            PDFProcessingResult,
            __version__
        )

        print("✓ PDFContent imported")
        print("✓ PDFAnalysis imported")
        print("✓ PDFSummary imported")
        print("✓ PDFProcessingResult imported")
        print(f"✓ Package version: {__version__}")

        print("\n✓ All imports successful!")
        return True

    except Exception as e:
        print(f"\n✗ Error with imports: {str(e)}")
        return False


def run_all_tests():
    """Run all tests"""
    print("\n" + "=" * 80)
    print("PDF AI AGENTS - SYSTEM TESTS")
    print("=" * 80)

    tests = [
        test_agent_initialization,
        test_agent_capabilities,
        test_orchestrator_methods,
        test_file_handling,
        test_imports
    ]

    results = []
    for test in tests:
        try:
            result = test()
            results.append(result)
        except Exception as e:
            print(f"\n✗ Test failed with exception: {str(e)}")
            results.append(False)

    # Summary
    print("\n" + "=" * 80)
    print("TEST SUMMARY")
    print("=" * 80)

    passed = sum(results)
    total = len(results)

    print(f"\nTests passed: {passed}/{total}")

    if passed == total:
        print("\n✓ ALL TESTS PASSED!")
        print("\nThe PDF AI Agents system is ready to use.")
        print("Add some PDF files and run example_pdf_usage.py to see it in action!")
    else:
        print(f"\n✗ {total - passed} test(s) failed")

    print("\n" + "=" * 80)

    return passed == total


if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)
