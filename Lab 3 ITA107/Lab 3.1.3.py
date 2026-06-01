def subsets(nums):
    result =[]

    def backtrack(start,path):
        result.append(path.copy())

        for i in range(start,len(nums)):
            #CHOOSE
            path.append(nums[i])

            #EXPLORE
            backtrack(i+1,path)

            #UNCHOOSE
            path.pop()
    backtrack(0,[])
    return result

#TEST
print('\n===Test Subsets===')
result1=subsets([1,2,3])
print(f'Tập con của [1,2,3]: {result1}')
print(f'Số tập con: {len(result1)}')

result2 = subsets([1,2])
print(f'\n Tập con của [1,2]: {result2}')
print(f'Số tập con: {len(result2)}')