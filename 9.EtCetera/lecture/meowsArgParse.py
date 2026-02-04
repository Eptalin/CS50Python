import argparse
import sys

# Convention:
# Single '-' for single letter. '-n'
# Double '--' for words. '--number'

parser = argparse.ArgumentParser(description="Meow like a cat")
parser.add_argument("-n", default=1, help="Number of times to meow", type=int)
args = parser.parse_args()

for _ in range(args.n):
    print("meow")