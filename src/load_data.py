from datasets import load_dataset

def load_swe_dataset():

    ds = load_dataset("ScaleAI/SWE-Atlas-QnA")

    split_name = list(ds.keys())[0]

    df = ds[split_name].to_pandas()

    return df