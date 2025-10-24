"""
PDF Analyzer Agent - Analyzes PDF content structure and extracts insights
"""
import re
from typing import Dict, List, Tuple
from collections import Counter
from dataclasses import dataclass
from .pdf_reader_agent import PDFContent


@dataclass
class PDFAnalysis:
    """Structure to hold PDF analysis results"""
    word_count: int
    unique_words: int
    average_words_per_page: float
    top_keywords: List[Tuple[str, int]]
    sections: List[str]
    urls: List[str]
    emails: List[str]
    numbers_stats: Dict[str, float]
    language_indicators: Dict[str, int]


class PDFAnalyzerAgent:
    """
    Agent responsible for analyzing PDF content and extracting insights.
    This agent can identify structure, keywords, entities, and patterns.
    """

    def __init__(self, name: str = "PDFAnalyzerAgent"):
        self.name = name
        self.stop_words = {
            'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for',
            'of', 'with', 'by', 'from', 'as', 'is', 'was', 'are', 'were', 'been',
            'be', 'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would',
            'could', 'should', 'may', 'might', 'must', 'can', 'this', 'that',
            'these', 'those', 'i', 'you', 'he', 'she', 'it', 'we', 'they'
        }

    def analyze(self, pdf_content: PDFContent) -> PDFAnalysis:
        """
        Perform comprehensive analysis on PDF content

        Args:
            pdf_content: PDFContent object from PDFReaderAgent

        Returns:
            PDFAnalysis object containing analysis results
        """
        print(f"[{self.name}] Starting analysis of PDF...")

        # Get all text
        all_text = "\n".join(pdf_content.text_content.values())

        # Word count analysis
        words = self._extract_words(all_text)
        word_count = len(words)
        unique_words = len(set(words))
        avg_words_per_page = word_count / pdf_content.num_pages if pdf_content.num_pages > 0 else 0

        # Keyword extraction
        top_keywords = self._extract_keywords(words, top_n=20)

        # Section detection
        sections = self._detect_sections(all_text)

        # URL extraction
        urls = self._extract_urls(all_text)

        # Email extraction
        emails = self._extract_emails(all_text)

        # Number statistics
        numbers_stats = self._analyze_numbers(all_text)

        # Language indicators
        language_indicators = self._detect_language_indicators(all_text)

        analysis = PDFAnalysis(
            word_count=word_count,
            unique_words=unique_words,
            average_words_per_page=avg_words_per_page,
            top_keywords=top_keywords,
            sections=sections,
            urls=urls,
            emails=emails,
            numbers_stats=numbers_stats,
            language_indicators=language_indicators
        )

        print(f"[{self.name}] Analysis complete: {word_count} words, {unique_words} unique words")
        return analysis

    def _extract_words(self, text: str) -> List[str]:
        """Extract all words from text"""
        # Remove punctuation and split
        words = re.findall(r'\b[a-zA-Z]+\b', text.lower())
        return words

    def _extract_keywords(self, words: List[str], top_n: int = 20) -> List[Tuple[str, int]]:
        """Extract top keywords excluding stop words"""
        # Filter stop words
        filtered_words = [w for w in words if w not in self.stop_words and len(w) > 3]

        # Count frequencies
        word_freq = Counter(filtered_words)

        # Return top N
        return word_freq.most_common(top_n)

    def _detect_sections(self, text: str) -> List[str]:
        """Detect section headings in the document"""
        # Common section patterns
        patterns = [
            r'^[A-Z][A-Z\s]{3,}$',  # ALL CAPS headings
            r'^\d+\.\s+[A-Z].*$',   # Numbered sections
            r'^[A-Z][a-z]+:.*$',    # Title: format
            r'^#+\s+.*$',           # Markdown headers
        ]

        sections = []
        for line in text.split('\n'):
            line = line.strip()
            if len(line) < 3 or len(line) > 100:
                continue

            for pattern in patterns:
                if re.match(pattern, line):
                    sections.append(line)
                    break

        print(f"[{self.name}] Detected {len(sections)} potential sections")
        return sections[:50]  # Limit to top 50

    def _extract_urls(self, text: str) -> List[str]:
        """Extract URLs from text"""
        url_pattern = r'https?://[^\s<>"{}|\\^`\[\]]+'
        urls = re.findall(url_pattern, text)
        print(f"[{self.name}] Found {len(urls)} URLs")
        return list(set(urls))  # Remove duplicates

    def _extract_emails(self, text: str) -> List[str]:
        """Extract email addresses from text"""
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        emails = re.findall(email_pattern, text)
        print(f"[{self.name}] Found {len(emails)} email addresses")
        return list(set(emails))  # Remove duplicates

    def _analyze_numbers(self, text: str) -> Dict[str, float]:
        """Extract and analyze numeric data"""
        # Find all numbers
        numbers = re.findall(r'\b\d+\.?\d*\b', text)
        numbers = [float(n) for n in numbers]

        if not numbers:
            return {}

        stats = {
            'count': len(numbers),
            'min': min(numbers),
            'max': max(numbers),
            'average': sum(numbers) / len(numbers)
        }

        print(f"[{self.name}] Found {len(numbers)} numeric values")
        return stats

    def _detect_language_indicators(self, text: str) -> Dict[str, int]:
        """Detect language indicators in the document"""
        indicators = {
            'questions': len(re.findall(r'\?', text)),
            'exclamations': len(re.findall(r'!', text)),
            'uppercase_words': len(re.findall(r'\b[A-Z]{2,}\b', text)),
            'bullet_points': len(re.findall(r'^\s*[•\-\*]\s', text, re.MULTILINE)),
            'parentheses': len(re.findall(r'\(.*?\)', text)),
        }

        return indicators

    def get_summary_stats(self, analysis: PDFAnalysis) -> str:
        """Generate a human-readable summary of the analysis"""
        summary = f"""
PDF Analysis Summary:
====================
Total Words: {analysis.word_count}
Unique Words: {analysis.unique_words}
Average Words per Page: {analysis.average_words_per_page:.1f}

Top Keywords:
{chr(10).join([f"  - {word}: {count}" for word, count in analysis.top_keywords[:10]])}

Document Structure:
  - Sections Found: {len(analysis.sections)}
  - URLs: {len(analysis.urls)}
  - Email Addresses: {len(analysis.emails)}

Numeric Content:
{chr(10).join([f"  - {key}: {value:.2f}" for key, value in analysis.numbers_stats.items()])}

Language Features:
{chr(10).join([f"  - {key}: {value}" for key, value in analysis.language_indicators.items()])}
"""
        return summary
