def even_square_sum(numbers):
    return sum(number * number for number in numbers if number % 2 == 0)


if __name__ == "__main__":
    assert even_square_sum([]) == 0
    assert even_square_sum([1, 2, 3, 4]) == 20
    assert even_square_sum([-2, -3, 0, 5]) == 4
    assert even_square_sum([1, 3, 5]) == 0
    print("All tests passed.")
