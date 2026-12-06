import os
import sys
import argparse
from pathlib import Path

parser = argparse.ArgumentParser()


p_file: str = os.path.abspath(__file__)
p_file_dir: str = os.path.dirname(p_file)
p_temp_dir = os.path.join(p_file_dir, "temp")