"""
PDF Summarizer Agent - Creates summaries and extracts key information from PDFs
"""
import re
from typing import List, Dict
from collections import Counter
from dataclasses import dataclass
from .pdf_reader_agent import PDFContent


@dataclass
class PDFSummary:
    """Structure to hold PDF summary"""
    title: str
    main_topics: List[str]
    key_sentences: List[str]
    abstract: str
    page_summaries: Dict[int, str]


class PDFSummarizerAgent:
    """
    Agent responsible for summarizing PDF content.
    Uses extractive summarization techniques to identify key content.
    """

    def __init__(self, name: str = "PDFSummarizerAgent"):
        self.name = name

    def summarize(self, pdf_content: PDFContent, num_sentences: int = 5) -> PDFSummary:
        """
        Create a comprehensive summary of the PDF

        Args:
            pdf_content: PDFContent object from PDFReaderAgent
            num_sentences: Number of key sentences to extract

        Returns:
            PDFSummary object containing the summary
        """
        print(f"[{self.name}] Creating summary...")

        # Get all text
        all_text = "\n".join(pdf_content.text_content.values())

        # Extract title
        title = self._extract_title(pdf_content)

        # Identify main topics
        main_topics = self._extract_main_topics(all_text)

        # Extract key sentences
        key_sentences = self._extract_key_sentences(all_text, num_sentences)

        # Create abstract
        abstract = self._create_abstract(all_text, key_sentences)

        # Summarize each page
        page_summaries = self._summarize_pages(pdf_content)

        summary = PDFSummary(
            title=title,
            main_topics=main_topics,
            key_sentences=key_sentences,
            abstract=abstract,
            page_summaries=page_summaries
        )

        print(f"[{self.name}] Summary created with {len(key_sentences)} key sentences")
        return summary

    def _extract_title(self, pdf_content: PDFContent) -> str:
        """Extract or infer the document title"""
        # First try metadata
        if pdf_content.metadata.get('title') and pdf_content.metadata['title'] != 'N/A':
            return pdf_content.metadata['title']

        # Try first page - look for title-like text
        if 1 in pdf_content.text_content:
            first_page = pdf_content.text_content[1]
            lines = first_page.split('\n')

            # Look for first substantial line
            for line in lines[:10]:
                line = line.strip()
                if len(line) > 10 and len(line) < 200:
                    return line

        return "Untitled Document"

    def _extract_main_topics(self, text: str, num_topics: int = 5) -> List[str]:
        """Extract main topics using keyword frequency"""
        # Extract words
        words = re.findall(r'\b[A-Z][a-z]+\b', text)  # Capitalized words often indicate topics

        # Count frequencies
        word_freq = Counter(words)

        # Get most common
        topics = [word for word, count in word_freq.most_common(num_topics) if count > 2]

        return topics[:num_topics]

    def _extract_key_sentences(self, text: str, num_sentences: int = 5) -> List[str]:
        """
        Extract key sentences using a simple scoring algorithm
        based on word frequency and sentence position
        """
        # Split into sentences
        sentences = self._split_into_sentences(text)

        if len(sentences) <= num_sentences:
            return sentences

        # Calculate word frequencies
        words = re.findall(r'\b[a-z]+\b', text.lower())
        word_freq = Counter(words)

        # Score each sentence
        sentence_scores = []
        for i, sentence in enumerate(sentences):
            # Skip very short sentences
            if len(sentence.split()) < 5:
                continue

            # Calculate score based on word frequencies
            sentence_words = re.findall(r'\b[a-z]+\b', sentence.lower())
            score = sum(word_freq.get(word, 0) for word in sentence_words)

            # Boost score for sentences at the beginning
            if i < len(sentences) * 0.1:  # First 10% of document
                score *= 1.5

            sentence_scores.append((score, sentence, i))

        # Sort by score and return top sentences, ordered by position
        top_sentences = sorted(sentence_scores, key=lambda x: x[0], reverse=True)[:num_sentences]
        top_sentences = sorted(top_sentences, key=lambda x: x[2])  # Re-order by position

        return [sentence for _, sentence, _ in top_sentences]

    def _split_into_sentences(self, text: str) -> List[str]:
        """Split text into sentences"""
        # Simple sentence splitter
        sentences = re.split(r'[.!?]+', text)
        sentences = [s.strip() for s in sentences if len(s.strip()) > 10]
        return sentences

    def _create_abstract(self, text: str, key_sentences: List[str]) -> str:
        """Create a brief abstract from key sentences"""
        # Take first 3 key sentences
        abstract_sentences = key_sentences[:3]
        abstract = " ".join(abstract_sentences)

        # Limit to reasonable length
        if len(abstract) > 500:
            abstract = abstract[:497] + "..."

        return abstract

    def _summarize_pages(self, pdf_content: PDFContent) -> Dict[int, str]:
        """Create brief summaries for each page"""
        page_summaries = {}

        for page_num, page_text in pdf_content.text_content.items():
            # Get first meaningful sentence or first 200 chars
            sentences = self._split_into_sentences(page_text)

            if sentences:
                summary = sentences[0]
                if len(summary) > 200:
                    summary = summary[:197] + "..."
            else:
                summary = page_text[:200].strip()
                if len(page_text) > 200:
                    summary += "..."

            page_summaries[page_num] = summary

        return page_summaries

    def create_report(self, summary: PDFSummary) -> str:
        """Generate a formatted summary report"""
        report = f"""
PDF Summary Report
==================

Title: {summary.title}

Main Topics:
{chr(10).join([f"  - {topic}" for topic in summary.main_topics])}

Abstract:
{summary.abstract}

Key Points:
{chr(10).join([f"  {i+1}. {sentence}" for i, sentence in enumerate(summary.key_sentences)])}

Page-by-Page Summary:
{chr(10).join([f"  Page {num}: {text}" for num, text in sorted(summary.page_summaries.items())])}
"""
        return report

    def extract_key_information(self, pdf_content: PDFContent) -> Dict[str, any]:
        """Extract structured key information from PDF"""
        all_text = "\n".join(pdf_content.text_content.values())

        info = {
            'dates': self._extract_dates(all_text),
            'names': self._extract_names(all_text),
            'organizations': self._extract_organizations(all_text),
            'technical_terms': self._extract_technical_terms(all_text),
        }

        return info

    def _extract_dates(self, text: str) -> List[str]:
        """Extract date patterns"""
        date_patterns = [
            r'\d{1,2}/\d{1,2}/\d{2,4}',  # MM/DD/YYYY
            r'\d{4}-\d{2}-\d{2}',         # YYYY-MM-DD
            r'\b(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* \d{1,2},? \d{4}\b',  # Month DD, YYYY
        ]

        dates = []
        for pattern in date_patterns:
            dates.extend(re.findall(pattern, text, re.IGNORECASE))

        return list(set(dates))

    def _extract_names(self, text: str) -> List[str]:
        """Extract potential person names (simple heuristic)"""
        # Look for capitalized words that might be names
        name_pattern = r'\b[A-Z][a-z]+ [A-Z][a-z]+\b'
        names = re.findall(name_pattern, text)

        # Filter common false positives
        filtered = [name for name in names if name not in ['The United', 'New York', 'Los Angeles']]

        return list(set(filtered))[:20]  # Limit to 20

    def _extract_organizations(self, text: str) -> List[str]:
        """Extract potential organization names"""
        # Look for capitalized multi-word phrases
        org_pattern = r'\b[A-Z][A-Za-z]+(?: [A-Z][A-Za-z]+)+\b'
        orgs = re.findall(org_pattern, text)

        return list(set(orgs))[:20]  # Limit to 20

    def _extract_technical_terms(self, text: str) -> List[str]:
        """Extract potential technical terms (words with specific patterns)"""
        # Look for compound words with hyphens or underscores
        technical_pattern = r'\b[a-z]+[-_][a-z]+\b'
        terms = re.findall(technical_pattern, text, re.IGNORECASE)

        return list(set(terms))[:20]  # Limit to 20
