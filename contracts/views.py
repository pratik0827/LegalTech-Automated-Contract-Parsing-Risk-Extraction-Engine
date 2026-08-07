from rest_framework import viewsets, parsers, status
from rest_framework.response import Response
from .models import Document
from .serializers import DocumentSerializer
from .services.pdf_extractor import extract_text_from_pdf
from .services.nlp_engine import analyze_document

class DocumentViewSet(viewsets.ModelViewSet):
    queryset = Document.objects.all().order_by('-uploaded_at')
    serializer_class = DocumentSerializer
    parser_classes = [parsers.MultiPartParser, parsers.FormParser]

    def create(self, request, *args, **kwargs):
        file_obj = request.data.get('file')
        if not file_obj:
            return Response({"detail": "No file uploaded."}, status=status.HTTP_400_BAD_REQUEST)

        # Create Document instance
        document = Document.objects.create(file=file_obj)

        # Extract text using PyMuPDF
        extracted_text = extract_text_from_pdf(document.file.path)

        # Run NLP analysis and create ExtractedClauses & RiskFlags
        analyze_document(document, extracted_text)

        # Mark as processed
        document.processed = True
        document.save()

        # Return full nested serialized object
        serializer = self.get_serializer(document)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
