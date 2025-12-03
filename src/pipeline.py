from extract import extract
from transform import transform
from load import load

def run_pipeline():
    print("---- START PIPELINE ----")
    extract()
    df = transform()
    load()
    print("---- PIPELINE FERTIG ----")

if __name__ == "__main__":
    run_pipeline()
