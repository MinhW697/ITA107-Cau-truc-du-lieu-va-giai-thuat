def permutations(nums):
    result = []
    
    def backtrack(path,remaining):
        #Base case:
        if len(path) == len(nums):
            result.append(path.copy())
            return
        
        for i in range(len(remaining)):
            path.append(remaining[i])

            new_remaining = remaining[:i] + remaining[i+1:]
            backtrack(path,new_remaining)

            path.pop()

    backtrack([],nums)
    return result

print("===Test permutations===")
result1 = permutations([1,2,3])
print(f'Hoán vị của [1,2,3]: {result1}')
print(f'Số hoán vị: {len(result1)}')

result2 = permutations([1,2])
print(f'\nHoán vị của [1,2]: {result2}')
print(f'Số hoán vị: {len(result2)}') 
