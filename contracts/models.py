from django.db import models
import uuid

class Document(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    file = models.FileField(upload_to='contracts/')
    uploaded_at = models.DateTimeField(auto_now_add=True)
    processed = models.BooleanField(default=False)

    def __str__(self):
        return f"Document {self.id} - {self.file.name}"

class ExtractedClause(models.Model):
    CLAUSE_TYPES = [
        ('GOVERNING_LAW', 'Governing Law / Jurisdiction'),
        ('PARTIES', 'Contracting Parties'),
        ('DATE', 'Signing Date'),
        ('GENERAL', 'General Paragraph'),
    ]

    document = models.ForeignKey(Document, on_delete=models.CASCADE, related_name='clauses')
    clause_type = models.CharField(max_length=50, choices=CLAUSE_TYPES, default='GENERAL')
    text = models.TextField()

    def __str__(self):
        return f"{self.clause_type} for {self.document.id}"

class RiskFlag(models.Model):
    document = models.ForeignKey(Document, on_delete=models.CASCADE, related_name='risks')
    risk_type = models.CharField(max_length=100)
    snippet = models.TextField()
    risk_score = models.IntegerField(default=1) # E.g., 1 to 5, where 5 is highest risk

    def __str__(self):
        return f"Risk: {self.risk_type} (Score: {self.risk_score})"
