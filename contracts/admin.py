from django.contrib import admin
from .models import Document, ExtractedClause, RiskFlag

class ExtractedClauseInline(admin.StackedInline):
    model = ExtractedClause
    extra = 0
    readonly_fields = ('clause_type', 'text')

class RiskFlagInline(admin.StackedInline):
    model = RiskFlag
    extra = 0
    readonly_fields = ('risk_type', 'snippet', 'risk_score')

@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    list_display = ('id', 'file', 'uploaded_at', 'processed')
    list_filter = ('processed', 'uploaded_at')
    readonly_fields = ('id', 'uploaded_at')
    inlines = [ExtractedClauseInline, RiskFlagInline]

@admin.register(ExtractedClause)
class ExtractedClauseAdmin(admin.ModelAdmin):
    list_display = ('id', 'document', 'clause_type')
    list_filter = ('clause_type',)

@admin.register(RiskFlag)
class RiskFlagAdmin(admin.ModelAdmin):
    list_display = ('id', 'document', 'risk_type', 'risk_score')
    list_filter = ('risk_score',)
