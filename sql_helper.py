#!/usr/bin/env python3
"""MiMo SQL Helper - Natural language to SQL."""
import os, argparse
from openai import OpenAI

client = OpenAI(api_key=os.getenv("MIMO_API_KEY"), base_url="https://api.xiaomimimo.com/v1")

def nl_to_sql(question, schema="", dialect="postgresql"):
    r = client.chat.completions.create(model="mimo-v2.5-pro", messages=[
        {"role": "system", "content": f"Convert to {dialect} SQL. Output ONLY query. {f'Schema: {schema}' if schema else ''}"},
        {"role": "user", "content": question}])
    return r.choices[0].message.content.strip().strip("`").strip("sql")

if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("question"); p.add_argument("--schema", default="")
    a = p.parse_args(); print(nl_to_sql(a.question, a.schema))
