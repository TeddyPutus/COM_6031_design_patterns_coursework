import time
from abc import ABC, abstractmethod
import copy


class Document(ABC):
    # Common interface ensuring all document types are compatible with the system.

    @abstractmethod
    def clone(self):
        pass

    @abstractmethod
    def display(self):
        pass


class PdfDocument(Document):
    def __init__(self, watermark: str):
        time.sleep(5) # watermark must be retrieved from a database and converted to an image which takes time
        self.watermark = watermark
        self.content = "Blank PDF Layout"

    def clone(self) -> 'PdfDocument':
        # Instead of initialising a new PDF which requires heavy processing,
        # just make a copy of the existing template. Heavy processing is only donee once.
        return copy.deepcopy(self)

    def display(self):
        print(f"[PDF] {self.content} (Watermark: {self.watermark})")


class WordDocument(Document):
    def __init__(self, font: str):
        time.sleep(2) # Some long running set up.
        self.font = font
        self.content = "Blank Word Canvas"

    def clone(self) -> 'WordDocument':
        return copy.deepcopy(self)

    def display(self):
        print(f"<WORD> {self.content} (Font: {self.font})")


class DocumentRegistry:
    # Stores pre-configured templates which can be copied.

    def __init__(self):
        self._templates = {}

    def register_template(self, name: str, document: Document):
        self._templates[name] = document

    def create_document(self, name: str) -> Document:
        # The client asks for a clone without knowing the concrete class.
        template = self._templates.get(name)
        if not template:
            raise ValueError("Template not found.")

        # The client interacts with the common interface's creation method
        return template.clone()


if __name__ == "__main__":
    print("--- Prototype Pattern ---")

    # configure your base templates once
    registry = DocumentRegistry()
    registry.register_template("Standard_PDF", PdfDocument(watermark="CONFIDENTIAL"))
    registry.register_template("Standard_Word", WordDocument(font="Times New Roman"))

    # create new documents instantly by cloning
    # example use case: system is generating hundreds of invoices with the company logo.
    # Instead of taking 5 seconds per document to render the image
    # it can be done once, cloned and then the invoice specifics added to the document.
    new_pdf = registry.create_document("Standard_PDF")
    new_pdf.content = "Q3 Earnings Report"
    new_pdf.display()

    new_pdf_2 = registry.create_document("Standard_PDF")
    new_pdf_2.content = "Q4 Earnings Report"
    new_pdf_2.display()

    new_word = registry.create_document("Standard_Word")
    new_word.content = "Rough Draft Notes"
    new_word.display()