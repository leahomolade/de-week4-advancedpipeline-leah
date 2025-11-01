import time
from pipeline.api_client import APIClient
from pipeline.data_enrichment import DataEnrichment
from pipeline.data_analysis import DataAnalysis
from pipeline.data_storage import DataStorage

class OmniCartPipeline:
    def __init__(self):
        self.client = APIClient()
        self.enricher = DataEnrichment()
        self.analyzer = DataAnalysis()
        self.storage = DataStorage()

    def run(self):
        print("Starting OmniCart Data Pipeline...")

        # Step 1: Fetch data
        print("Fetching data from API...")
        data = self.client.fetch_data()
        print(f"Retrieved {len(data)} records from API.")

        # Step 2: Enrich data
        print("Enriching data...")
        enriched_data = self.enricher.enrich(data)
        print("Data enrichment complete.")

        # Step 3: Analyze data
        print("Analyzing data...")
        analysis_result = self.analyzer.analyze(enriched_data)
        print("Data analysis complete.")

        # Step 4: Store data
        print("Saving processed data to storage...")
        self.storage.save(analysis_result)
        print("Data successfully saved to storage.")

        print("Pipeline execution complete.")

if __name__ == "__main__":
    start_time = time.time()
    pipeline = OmniCartPipeline()
    pipeline.run()
    end_time = time.time()
    print(f"Total runtime: {round(end_time - start_time, 2)} seconds")
