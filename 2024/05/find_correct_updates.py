import numpy as np
from data import page_ordering_dict, pages_to_produce

correct_sequences = []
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

    if sequence_valid:
        correct_sequences.append(production_sequence)

result = sum([
    correct_sequence[len(correct_sequence) // 2]
    for correct_sequence in correct_sequences
])

print(result)
