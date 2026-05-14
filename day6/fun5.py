def manyParam(*args):
    print(type(args))
    sum = 0
    for i in args:
        sum+=i
        return sum
print(manyParam(1,2,3,4,5,6,7,8,9,10))
print(manyParam(1,2,3,4,5))
print('-'*30)
