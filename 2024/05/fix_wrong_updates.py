import numpy as np
from data import page_ordering_dict, pages_to_produce

wrong_sequences = []
for production_sequence in pages_to_produce:
    sequence_valid = True
    for page_index, current_page in enumerate(production_sequence):
        if current_page not in page_ordering_dict.keys():
            continue

        pages_to_be_after = page_ordering_dict[current_page]

        for page_to_be_after in pages_to_be_after:
            if page_to_be_after not in production_sequence:
                continue

            page_later_index = production_sequence.index(page_to_be_after)
            if page_later_index > page_index:
                continue

            sequence_valid = False
            break

        if not sequence_valid:
            break

    if not sequence_valid:
        wrong_sequences.append(production_sequence)


def fix_sequence(wrong_seq):

    def count_after(num, idx):
        other_numbers = set(wrong_seq[:idx] + wrong_seq[idx + 1:])
        if num in page_ordering_dict.keys():
            all_numbers_after = set(page_ordering_dict[num])
        else:
            all_numbers_after = set()

        expected_numbers_after = other_numbers.intersection(all_numbers_after)
        count = len(expected_numbers_after)
        return count

    number_with_index = [(number, index)
                         for index, number in enumerate(wrong_seq)]

    sorted_seq_pairs = sorted(
        number_with_index,
        key=lambda num_idx: count_after(num_idx[0], num_idx[1]),
        reverse=True)
    fixed_seq = [pair[0] for pair in sorted_seq_pairs]
    return fixed_seq


fixed_sequences = []
for wrong_sequence in wrong_sequences:
    fixed_sequence = fix_sequence(wrong_sequence)
    fixed_sequences.append(fixed_sequence)

result = sum([
    fixed_sequences[len(fixed_sequences) // 2]
    for fixed_sequences in fixed_sequences
])

print(result)
