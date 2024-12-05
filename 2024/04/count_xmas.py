import numpy as np

from data import letter_array

pattern = "XMAS"


def extract_words_from_position(row_idx, col_idx):
    min_row, min_col = 0, 0
    max_row, max_col = len(letter_array) - 1, len(letter_array[0]) - 1

    all_words = []

    top_index = row_idx - (len(pattern) - 1)
    bottow_index = row_idx + (len(pattern) - 1)
    left_index = col_idx - (len(pattern) - 1)
    right_index = col_idx + (len(pattern) - 1)

    # Above
    if top_index >= 0:
        all_words.append(letter_array[top_index:row_idx + 1, col_idx][::-1])
    # Below
    if bottow_index < len(letter_array):
        all_words.append(letter_array[row_idx:bottow_index + 1, col_idx])
    # Left
    if left_index >= 0:
        all_words.append(letter_array[row_idx, left_index:col_idx + 1][::-1])
    # Right
    if right_index < len(letter_array[0]):
        all_words.append(letter_array[row_idx, col_idx:right_index + 1])
    # Above left diagonal
    if top_index >= 0 and left_index >= 0:
        all_words.append(letter_array[top_index:row_idx + 1,
                                      left_index:col_idx + 1].diagonal()[::-1])
    # Bottom right diagonal
    if bottow_index < len(letter_array) and right_index < len(letter_array[0]):
        all_words.append(letter_array[row_idx:bottow_index + 1,
                                      col_idx:right_index + 1].diagonal())
    # Above right diagonal
    if top_index >= 0 and right_index < len(letter_array[0]):
        all_words.append(
            letter_array[top_index:row_idx + 1,
                         col_idx:right_index + 1][::-1].diagonal())
    # Bottom left diagonal
    if bottow_index < len(letter_array) and left_index >= 0:
        all_words.append(
            letter_array[row_idx:bottow_index + 1,
                         left_index:col_idx + 1][::-1].diagonal()[::-1])

    return all_words


total_count = 0
for row_index in range(len(letter_array)):
    for column_index in range(len(letter_array[0])):
        if letter_array[row_index, column_index] == pattern[0]:
            extracted_words = extract_words_from_position(
                row_index, column_index)
            correct_words = np.array(
                ["".join(word) for word in extracted_words]) == pattern
            total_count += np.count_nonzero(correct_words)

print(total_count)
