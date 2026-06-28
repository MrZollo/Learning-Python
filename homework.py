while True:
    a = int(input("Input number of sequence of numbers you want to input (0 to exit): "))
    if a == 0:
        break

    print("Input numbers:")
    numbers = []
    for _ in range(a):
        numbers.append(int(input()))

    max_sum = numbers[0]  
    current_sum = 0       

    for num in numbers:
        current_sum += num  
        if current_sum > max_sum:  
            max_sum = current_sum
        if current_sum < 0:  
            current_sum = 0

    print("Maximum sum of the said contiguous subsequence:")
    print(max_sum)
