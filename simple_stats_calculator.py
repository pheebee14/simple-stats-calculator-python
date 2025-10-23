prompt = input('Enter the numbers separated by a space: ').split()
data = [int(number) for number in prompt]
data.sort()
print(sorted(data))
def median(numberset):
    n = len(numberset)
    if n % 2 != 0:
        return numberset[n // 2]
    elif n % 2 == 0:
        middle1 = numberset[(n // 2) - 1]
        middle2 = numberset[n//2]
        median = (middle1 + middle2) / 2
        return median
   
def quartile1(numberset):
    n = len(numberset)
    lower = numberset[:n // 2]
    return median(lower)

def quartile3(numberset):
    n = len(numberset)
    if n % 2 == 0:
        upper_half = numberset[n // 2:]
    elif n % 2 != 0:
        upper_half = numberset[(n // 2) + 1:]
    return median(upper_half)

def interquartilerange(quartile3, quartile1):
    return quartile3 - quartile1

def rangeofnumbers(numberset):
    minnum = numberset[0]
    maxnum = numberset[-1]
    return maxnum - minnum

print(f'median is: {median(data)}')
print(f'quartile1 is: {quartile1(data)}')
print(f'quartile3 is: {quartile3(data)}')
print(f'IQR is: {interquartilerange(quartile3(data), quartile1(data))}')
print(f'range is: {rangeofnumbers(data)}')