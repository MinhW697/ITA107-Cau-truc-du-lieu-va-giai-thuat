def combinations(nums,k):
    result = []

    def backtrack(start,path):
        #Base case:
        if len(path) == k:
            result.append(path.copy())
            return
        
        for i in range(start, len(nums)):
            #Choose
            path.append(nums[i])

            #EXPLORE:
            backtrack(i+1,path)

            #UNCHOOSE
            path.pop()

    backtrack(0,[])
    return result

#Test
print('\n===Test Combinations===')
result1 = combinations([1,2,3,4],2)
print(f'Tổ hợp 2 từ [1,2,3,4]: {result1}')
print(f'Số tổ hợp: {len(result1)}')

result2 = combinations([1,2,3],2)
print(f'\n Tổ hợp 2 từ [1,2,3]: {result2}')
print(f'Số tổ hợp: {len(result2)}')

