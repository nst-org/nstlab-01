def mean_absolute_deviation(nums):
    r"""Return the average distance of each number from the mean, rounded to 2 decimals.

    Examples:
        >>> mean_absolute_deviation([1, 2, 3, 4])
        2.0
        >>> mean_absolute_deviation([5, 5])
        0.0
    """
    m = sum(nums) / len(nums)
    return round(sum(abs(x - m) for x in nums) / len(nums), 2)
