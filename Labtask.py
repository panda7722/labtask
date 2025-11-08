def calculate_soul_number(student_id: str) -> int:
    digits = [int(c) for c in student_id if c.isdigit()]
    
    # 迭代求和
    def sum_digits(num_list):
        return sum(num_list)
    
    current_sum = sum_digits(digits)
    while current_sum > 9:
        # 将当前和拆分为单个数字再次求和
        current_sum = sum_digits([int(d) for d in str(current_sum)])
    return current_sum


