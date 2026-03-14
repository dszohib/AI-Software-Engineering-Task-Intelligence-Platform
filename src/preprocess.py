import pandas as pd
import json

def preprocess(df):

    df = df.dropna()

    # compute prompt length
    df["prompt_length"] = df["prompt"].apply(lambda x: len(str(x)))

    # parse rubric JSON if needed
    def parse_rubric(x):
        try:
            return json.loads(x)
        except:
            return None

    df["rubric_parsed"] = df["rubric"].apply(parse_rubric)

    return df