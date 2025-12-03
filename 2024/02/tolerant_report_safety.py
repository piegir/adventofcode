import numpy as np
from data import numpy_data


def is_report_safe(report):
    for i in range(len(report)):
        # Remove one level from report
        altered_report = np.array(list(report[:i]) + list(report[(i + 1):]))
        diffs = np.diff(altered_report)
        all_diffs_positive = np.all(diffs > 0)
        all_diffs_negative = np.all(diffs < 0)
        if not all_diffs_positive and not all_diffs_negative:
            continue
        all_diffs_small = np.all(np.abs(diffs) <= 3)
        if not all_diffs_small:
            continue
        return True
    return False


result = np.count_nonzero([is_report_safe(report) for report in numpy_data])

print(result)
