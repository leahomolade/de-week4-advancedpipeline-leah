import pytest
from pipeline.data_enrichment import DataEnrichment

def test_enrichment_returns_list():
    enricher = DataEnrichment()
    sample_data = [{"id": 1, "price": 100}]
    enriched = enricher.enrich(sample_data)
    assert isinstance(enriched, list)
    assert "enriched" in enriched[0]
