import spacy
import re
from ..models import ExtractedClause, RiskFlag

try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    print("Warning: spaCy model 'en_core_web_sm' not found. Please install it.")
    nlp = None

RISK_KEYWORDS = {
    "indemnify": 5,
    "indemnification": 5,
    "unlimited liability": 5,
    "exclusive": 3,
    "sole discretion": 4,
    "without notice": 4,
    "liquidated damages": 3,
    "hold harmless": 4
}

def analyze_document(document, text):
    """
    Parses the text and creates ExtractedClause and RiskFlag records.
    """
    if not text:
        return
        
    paragraphs = [p.strip() for p in text.split('\n\n') if p.strip()]
    
    for para in paragraphs:
        # Detect clause types
        clause_type = 'GENERAL'
        lower_para = para.lower()
        
        if "governing law" in lower_para or "jurisdiction" in lower_para:
            clause_type = 'GOVERNING_LAW'
            
        elif "this agreement is entered into" in lower_para or "by and between" in lower_para:
            clause_type = 'PARTIES'
            
        elif "dated as of" in lower_para or "effective date" in lower_para:
            clause_type = 'DATE'
            
        # Create Clause
        ExtractedClause.objects.create(
            document=document,
            clause_type=clause_type,
            text=para
        )
        
        # Risk Scoring
        highest_risk = 0
        triggered_risks = []
        
        for keyword, score in RISK_KEYWORDS.items():
            if re.search(r'\b' + re.escape(keyword) + r'\b', lower_para):
                triggered_risks.append(keyword)
                if score > highest_risk:
                    highest_risk = score
                    
        if triggered_risks:
            RiskFlag.objects.create(
                document=document,
                risk_type=", ".join(triggered_risks),
                snippet=para,
                risk_score=highest_risk
            )
            
    # Try to extract exact entities using spaCy (if loaded and if it's a PARTIES or DATE clause)
    # We could do more advanced entity extraction here
    if nlp:
        doc_spacy = nlp(text[:100000])  # limit size for performance
        # E.g. print entities for debugging:
        # for ent in doc_spacy.ents:
        #    if ent.label_ in ['ORG', 'DATE', 'PERSON']:
        #        pass
