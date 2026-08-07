from rest_framework import serializers
from .models import Document, ExtractedClause, RiskFlag

class ExtractedClauseSerializer(serializers.ModelSerializer):
    class Meta:
        model = ExtractedClause
        fields = ['id', 'clause_type', 'text']

class RiskFlagSerializer(serializers.ModelSerializer):
    class Meta:
        model = RiskFlag
        fields = ['id', 'risk_type', 'snippet', 'risk_score']

class DocumentSerializer(serializers.ModelSerializer):
    clauses = ExtractedClauseSerializer(many=True, read_only=True)
    risks = RiskFlagSerializer(many=True, read_only=True)

    class Meta:
        model = Document
        fields = ['id', 'file', 'uploaded_at', 'processed', 'clauses', 'risks']
        read_only_fields = ['processed', 'clauses', 'risks']
