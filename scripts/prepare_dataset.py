import os
import argparse

parser = argparse.ArgumentParser()
parser.add_argument("--input_dir", required=True)
args = parser.parse_args()

print("Dataset path:", args.input_dir)
print("Files:", os.listdir(args.input_dir))