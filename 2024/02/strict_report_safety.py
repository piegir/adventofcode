import numpy as np
from data import numpy_data


def is_report_safe(report):
    diffs = np.diff(report)
    all_diffs_positive = np.all(diffs > 0)
    all_diffs_negative = np.all(diffs < 0)
    if not all_diffs_positive and not all_diffs_negative:
        return False
    all_diffs_small = np.all(np.abs(diffs) <= 3)
    if not all_diffs_small:
        return False
    return True


result = np.count_nonzero([is_report_safe(report) for report in numpy_data])

print(result)
