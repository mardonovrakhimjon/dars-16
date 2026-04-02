nums = [3, 5, 3, 2, 5, 5, 1]

m_num = [0]
for num in nums:
    if nums.count(num) > nums.count(m_num):
        m_num = num

print(m_num)