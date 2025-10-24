"""
PDF Reader Agent - Extracts text and metadata from PDF files
"""
import os
from pathlib import Path
from typing import Dict, List, Optional
import PyPDF2
from dataclasses import dataclass


@dataclass
class PDFContent:
    """Structure to hold PDF content and metadata"""
    file_path: str
    num_pages: int
    text_content: Dict[int, str]  # page_number: text
    metadata: Dict[str, any]
    total_chars: int


class PDFReaderAgent:
    """
    Agent responsible for reading PDF files and extracting text content.
    This agent can handle multiple PDF formats and extract text page by page.
    """

    def __init__(self, name: str = "PDFReaderAgent"):
        self.name = name
        self.supported_formats = ['.pdf']

    def can_handle(self, file_path: str) -> bool:
        """Check if the file can be handled by this agent"""
        return Path(file_path).suffix.lower() in self.supported_formats

    def read_pdf(self, file_path: str) -> Optional[PDFContent]:
        """
        Read a PDF file and extract all text content

        Args:
            file_path: Path to the PDF file

        Returns:
            PDFContent object containing extracted text and metadata
        """
        if not os.path.exists(file_path):
            print(f"[{self.name}] Error: File not found - {file_path}")
            return None

        if not self.can_handle(file_path):
            print(f"[{self.name}] Error: Unsupported file format - {file_path}")
            return None

        try:
            print(f"[{self.name}] Reading PDF: {file_path}")

            with open(file_path, 'rb') as pdf_file:
                pdf_reader = PyPDF2.PdfReader(pdf_file)

                # Extract metadata
                metadata = {}
                if pdf_reader.metadata:
                    metadata = {
                        'title': pdf_reader.metadata.get('/Title', 'N/A'),
                        'author': pdf_reader.metadata.get('/Author', 'N/A'),
                        'subject': pdf_reader.metadata.get('/Subject', 'N/A'),
                        'creator': pdf_reader.metadata.get('/Creator', 'N/A'),
                        'producer': pdf_reader.metadata.get('/Producer', 'N/A'),
                    }

                # Extract text from each page
                text_content = {}
                total_chars = 0

                num_pages = len(pdf_reader.pages)
                print(f"[{self.name}] Found {num_pages} pages")

                for page_num in range(num_pages):
                    page = pdf_reader.pages[page_num]
                    text = page.extract_text()
                    text_content[page_num + 1] = text  # 1-indexed pages
                    total_chars += len(text)
                    print(f"[{self.name}] Extracted {len(text)} characters from page {page_num + 1}")

                pdf_content = PDFContent(
                    file_path=file_path,
                    num_pages=num_pages,
                    text_content=text_content,
                    metadata=metadata,
                    total_chars=total_chars
                )

                print(f"[{self.name}] Successfully read PDF: {num_pages} pages, {total_chars} total characters")
                return pdf_content

        except Exception as e:
            print(f"[{self.name}] Error reading PDF: {str(e)}")
            return None

    def get_page_text(self, pdf_content: PDFContent, page_num: int) -> Optional[str]:
        """Get text from a specific page"""
        if page_num in pdf_content.text_content:
            return pdf_content.text_content[page_num]
        return None

    def get_all_text(self, pdf_content: PDFContent) -> str:
        """Get all text from the PDF as a single string"""
        return "\n\n".join([
            f"--- Page {page_num} ---\n{text}"
            for page_num, text in sorted(pdf_content.text_content.items())
        ])

    def search_text(self, pdf_content: PDFContent, query: str, case_sensitive: bool = False) -> List[Dict]:
        """
        Search for text across all pages

        Returns:
            List of dictionaries containing page_num and matching context
        """
        results = []
        search_query = query if case_sensitive else query.lower()

        for page_num, text in pdf_content.text_content.items():
            search_text = text if case_sensitive else text.lower()
            if search_query in search_text:
                # Find context around the match
                index = search_text.index(search_query)
                start = max(0, index - 100)
                end = min(len(text), index + len(query) + 100)
                context = text[start:end]

                results.append({
                    'page_num': page_num,
                    'context': context,
                    'position': index
                })

        print(f"[{self.name}] Found {len(results)} matches for '{query}'")
        return results
