import numpy as np
from utils.parse_input import parse_file

raw_data = parse_file("data.txt")

numpy_data = [np.array(row) for row in raw_data]
