
def count_consecutive_ones(arr):
    """Calculates the length of the longest series of consecutive 1s in a List. 
    Example: count_consecutive_ones([1,0,1,1,0,1,1,1,1,0,0], 1) -> 4 (the subarray of 4 consecutive 1s is the longest)

    Args:
        arr (List[int]): A list of integers.

    Returns:
        int: The length of the longest series of consecutive 1s in 'arr'.
    """
    max_count = 0
    current_count = 0

    for num in arr:
        if num == 1:
            current_count += 1
            max_count = max(max_count, current_count)
        else:
            current_count = 0

    return max_count

def max_group_count(input_list):
    """Given that the longest subarray of consecutive 1s in the list is of a given length, how many subarrays of 1s of that same length are there? 
    Example: max_group_count([1,0,1,1,0,1,1,1,1,0,0], 1) -> 1 (the longest subarray of consecutive 1s is of length 4 and there is only 1 of them)

    Args:
        input_list (List[int]): A list of integers.

    Returns:
        int: The count of subarrays of 1s that share the length of the longest subarray of 1s.
    """
    if not input_list:  # Check if the list is empty
        return 0

    max_group_size = 0
    current_count = 0
    occurrence_count = 0

    for value in input_list:
        if value == 1:
            current_count += 1  # Increment count for consecutive 1's
        else:
            if current_count > max_group_size:
                max_group_size = current_count  # Update max group size
                occurrence_count = 1  # Reset occurrence count for new max
            elif current_count == max_group_size:
                occurrence_count += 1  # Increment occurrence count for max size
            current_count = 0  # Reset count for the next group

    # Final check for the last group of 1's
    if current_count > max_group_size:
        max_group_size = current_count
        occurrence_count = 1
    elif current_count == max_group_size:
        occurrence_count += 1

    return occurrence_count


def max_spaces_between_ones(num_list):
    """Given a list of integers that may contain 1s, what is the maximum count of non-1 elements surrounded by 1s in the list? If there are 0 or 1 1s, then the result is 0.
    Example: 
        max_spaces_between_ones([1,0,1,1,0,0,0,1,1,1,1,0,0,0,0], 1) -> 3 (the longest subarray "bookended" by 1s is of length 3)

    Args:
        num_list (List[int]): A list of integers.

    Returns:
        int: The length of the longest subarray of non-1 elements with a 1 immediately before and after the subarray.
    """
    max_spaces = 0
    current_spaces = -1  # Start at -1 to ignore the first '1'

    for num in num_list:
        if num == 1:
            if current_spaces > max_spaces:
                max_spaces = current_spaces
            current_spaces = 0  # Reset the counter after finding a '1'
        elif current_spaces >= 0:  # Only count spaces after the first '1'
            current_spaces += 1

    return max_spaces

def count_groups(numbers, target):
    """Calculates the count of 'groups' of the target number in a List. 
    Example: count_groups([1,0,1,0,1,1,1,2,0], 1) -> 3 (there are 3 groups of consecutive 1s)

    Args:
        numbers (List[int]): A list of integers.
        target (int): The number that we are basing our groups on.

    Returns:
        int: The count of contiguous 'groups' of the target number that are in the 'numbers' list.
    """
    group_count = 0                # Initialize a counter for groups
    in_group = False               # Flag to track if we are currently in a group

    for number in numbers:
        if number == target:       # Check if the current number is the target
            if not in_group:       # If we are not already in a group
                group_count += 1   # Start a new group
                in_group = True    # Set the flag to indicate we are in a group
        else:
            in_group = False       # Reset the flag if the number is not the target

    return group_count

def highest_even(numbers):
    """Given a list of integers, return value of the largest even number. If there are none, return 0.
    Example: 
        max_spaces_between_ones([1,2,3,4,5,0,0) -> 4 (the largest even number in the list is 4)

    Args:
        numbers (List[int]): A list of integers.

    Returns:
        int | None: The largest even number in the list or 0.
    """
    even_numbers = [num for num in numbers if num % 2 == 0]
    return max(even_numbers) if even_numbers else 0  

def highest_odd(numbers):
    """Given a list of integers, return value of the largest odd number. If there are none, return 1.
    Example: 
        max_spaces_between_ones([1,2,3,4,5,0,0) -> 5 (the largest odd number in the list is 5)

    Args:
        numbers (List[int]): A list of integers.

    Returns:
        int | None: The largest odd number in the list or 1.
    """
    odd_numbers = [num for num in numbers if num % 2 == 1]
    return max(odd_numbers) if odd_numbers else 1 


def count_consecutive_ones(arr):
    """Calculates the length of the longest series of consecutive 1s in a List. 
    Example: count_consecutive_ones([1,0,1,1,0,1,1,1,1,0,0], 1) -> 4 (the subarray of 4 consecutive 1s is the longest)

    Args:
        arr (List[int]): A list of integers.

    Returns:
        int: The length of the longest series of consecutive 1s in 'arr'.
    """
    max_count = 0
    current_count = 0

    for num in arr:
        if num == 1:
            current_count += 1
            max_count = max(max_count, current_count)
        else:
            current_count = 0

    return max_count





# def find_zero_indices(my_list):
#     return [index for index, value in enumerate(my_list) if value == 0]