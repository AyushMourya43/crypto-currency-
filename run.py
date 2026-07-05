from src.pipeline import run_pipeline
df = run_pipeline()

if df is not None:
    print(df)