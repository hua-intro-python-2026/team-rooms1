# 1η Συνάρτηση κανόνα (rule)
def is_valid_check_time (hour):
    """Ελέγχει αν η ώρα (σε μορφή 0-23) είναι μεταξύ 08 και 20. """
    if 8<= hour <= 20:
        return True
    else:
        return False
# 2η Συνάρτηση κανόνα (rule): ελέγχει πολλές ώρες με λούπα (καλώντας την 1η Συνάρτηση)
def are_all_check_times_valid (hour_list):
    """ελέγχει αν όλες οι ώρες σε μία λίστα είναι μεταξύ 08 και 20."""
    for hour in hour_list:
        if not is_valid_check_time (hour):
            return False
    return True
print(are_all_check_times_valid([12,20,21]))