import numpy as np
from utils.parse_input import parse_file

raw_data = parse_file("data.txt")

numpy_data = np.array(raw_data)

first_list = numpy_data[:, 0]
second_list = numpy_data[:, 1]
