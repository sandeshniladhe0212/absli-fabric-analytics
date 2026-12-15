# Fabric workspace items

Create the actual Fabric items in your DEV workspace:
- `lh_bronze`: raw source extracts and ingestion audit metadata.
- `lh_silver`: cleaned, typed, deduplicated Delta tables.
- `wh_gold`: dimensional warehouse and business views.
- Pipelines: metadata-driven ingestion and orchestration.
- Notebooks: Bronze-to-Silver and Silver-to-Gold transformations.

Use Fabric Git integration to synchronize supported Fabric item definitions. Do not place real business data or credentials in Git.
