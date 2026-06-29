from abc import ABC, abstractmethod

class Document(ABC):
    # defines the operations that all concrete documents must implement.
    # As the system is going to interact with many different document types,
    # using an abstract class defines a common interface that abstracts away the specifics. The system doesn't need to
    # know the exact internals of each document type as long as the common interface has the required methods.

    def __init__(self, data: str) -> None:
        # State shared by all documents is initialised here
        self.data = data

    @abstractmethod
    def write(self, data: str) -> bool:
        """Appends data to the document. Returns True on success, False if blocked."""
        pass

    @abstractmethod
    def open(self) -> str:
        """Returns the formatted document data as a string."""
        pass


# Different documents have unique internal behaviour e.g. in this example a PDF is read-only after creation.
# Data formatting is also unique to each document type.
# This also adheres to SRP (single responsibility principle). If we used on class to handle all document type formatting
# It would be huge and complex. This approach uses smaller, simpler classes.
class PdfDocument(Document):
    def write(self, data: str) -> bool:
        # PDFs are read-only in this context
        print("Unable to edit PDF...")
        return False

    def open(self) -> str:
        return "[PDF_FORMATTING] " + str(self.data) + "[/PDF_FORMATTING]"


class WordDocument(Document):
    def write(self, data: str) -> bool:
        # Word documents allow appending data
        self.data += str(data)
        return True  # Fixed: Added explicit boolean return

    def open(self) -> str:
        return "<WORD_FORMATTING> " + str(self.data) + "</WORD_FORMATTING>"


class DocumentCreator(ABC):
    # creator class declares the factory method that returns a new product.

    @abstractmethod
    def create_document(self, data: str) -> Document:
        # The Factory Method. Subclasses MUST override this to instantiate
        # their specific concrete document.
        # These examples are quite simple, but in reality may require a lot of document specific logic e.g. rendering
        # data as an image.
        pass

    def create_and_read(self, data: str) -> str:
        # Core business logic. As document specific logic has been abstracted away this code will work with any
        # document/creator.
        # Call the factory method to get a concrete object
        doc = self.create_document(data)

        # Use the standard interface to interact with it
        return f"Creator logic -> {doc.open()}"

class PdfCreator(DocumentCreator):
    def create_document(self, data: str) -> Document:
        # More complex logic can be added here e.g. pre-processing the data
        return PdfDocument(data)


class WordCreator(DocumentCreator):
    def create_document(self, data: str) -> Document:
        return WordDocument(data)


def client_document_creation(creator: DocumentCreator, data: str):
    # The client code works with any creator instance. It does not need
    # to be coupled to specific Creator or Document classes.
    print(creator.create_and_read(data))


if __name__ == "__main__":
    print("--- Factory Method ---")

    # We pass the specific creator to the generic client code
    client_document_creation(PdfCreator(), "This is a PDF")
    client_document_creation(WordCreator(), "This is a word document")