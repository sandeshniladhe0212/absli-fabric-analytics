# Architecture

## Logical flow

```text
Synthetic source data (Python CSV extracts)
                 |
                 v
       Fabric Data Factory
                 |
                 v
        Bronze Lakehouse
     (raw, immutable source)
                 |
                 v
       Silver Lakehouse
 (clean, typed, deduplicated,
   validated business entities)
                 |
                 v
       Gold Warehouse
 (facts, dimensions, business KPIs)
                 |
                 v
       Power BI semantic model
                 |
                 v
        Executive dashboards
```

## Hybrid development approach
- Python creates deterministic, relational synthetic source extracts.
- SQL defines relational tables, keys, and post-load validation queries.
- Microsoft Fabric will later orchestrate ingestion and transformations.
- GitHub stores source code, SQL, configuration, and documentation.

## Medallion responsibilities
- Bronze: preserve source extracts with ingestion metadata and load timestamps.
- Silver: standardize data types, validate keys, handle duplicates, and apply data-quality rules.
- Gold: create dimensional models and business-ready measures.

## Environments
- DEV: experimentation and development.
- TEST: validation and user acceptance.
- PROD: approved deployment.

Fabric workspace Git integration synchronizes supported item definitions, not the actual Lakehouse/Warehouse data.
