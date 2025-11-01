from pipeline.api_client import APIClient
from pipeline.data_ingestor import DataIngestor
from pipeline.data_enricher import DataEnricher

def main():
    print("🚀 Fetching products...")
    client = APIClient()
    data = client.fetch_products()

    print("💾 Saving raw data...")
    DataIngestor.save_to_csv(data)

    print("✨ Enriching data...")
    DataEnricher.enrich_data()

if __name__ == "__main__":
    main()
