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

def generate_destiny_sequence(name: str, soul_number: int) -> list[int]:
    
    destiny_seq = []
    # 处理姓名
    processed_name = name.replace(" ", "").lower()
    
    for char in processed_name:
        if char.isalpha():
            # 计算字母顺序（a=1, b=2, ..., z=26）
            char_order = ord(char) - ord('a') + 1
            # 乘以灵魂数字，加入序列
            destiny_seq.append(char_order * soul_number)
    return destiny_seq