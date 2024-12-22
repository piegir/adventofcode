import pickle
import numpy as np
from itertools import product
from time import time


# from https://stackoverflow.com/a/20689091
def find_subsequence(seq, subseq):
    target = np.dot(subseq, subseq)
    candidates = np.where(np.correlate(seq, subseq, mode='valid') == target)[0]
    # some of the candidates entries may be false positives, double check
    check = candidates[:, np.newaxis] + np.arange(len(subseq))
    mask = np.all((np.take(seq, check) == subseq), axis=-1)
    return candidates[mask]


def get_total_banana_count(sequence, prices, price_changes):
    total_banana_count = 0
    for buyer_prices, buyer_changes in zip(prices, price_changes):
        sequence_locations = find_subsequence(buyer_changes, sequence)
        if len(sequence_locations) == 0:
            continue
        banana_count = buyer_prices[sequence_locations[0] + len(sequence)]
        total_banana_count += banana_count
    return total_banana_count


with open("all_2000_secret_numbers.txt", 'rb') as fp:
    all_secret_numbers = pickle.load(fp)

all_secret_numbers = np.array(all_secret_numbers)

all_prices = all_secret_numbers % 10

all_price_changes = np.diff(all_prices)

possible_change_sequences = list(product(list(range(-9, 10)), repeat=4))

best_banana_count = 0

start_time = time()
for sequence_count, this_change_sequence in enumerate(
        possible_change_sequences):
    this_sequence_banana_count = get_total_banana_count(
        this_change_sequence, all_prices, all_price_changes)
    if this_sequence_banana_count > best_banana_count:
        best_banana_count = this_sequence_banana_count
        elapsed_time = time() - start_time
        remaining_time = elapsed_time * len(possible_change_sequences) / (
            sequence_count + 1)
        print(
            f"Processed {sequence_count + 1} sequences, to do: {len(possible_change_sequences) - sequence_count - 1}. "
            f"ETA: {remaining_time:.2f}s")
        print(f"{this_change_sequence}, {best_banana_count}")

print(best_banana_count)
