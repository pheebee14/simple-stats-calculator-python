import collections

def median(numberset: list[float]) -> float:
    n = len(numberset)
    if n % 2 != 0:
        return numberset[n // 2]
    elif n % 2 == 0:
        middle1 = numberset[(n // 2) - 1]
        middle2 = numberset[n//2]
        median = (middle1 + middle2) / 2
        return median
   
def quartile1(numberset: list[float]) -> float:
    n = len(numberset)
    lower = numberset[:n // 2]
    return median(lower)

def quartile3(numberset: list[float]) -> float:
    n = len(numberset)
    if n % 2 == 0:
        upper_half = numberset[n // 2:]
    elif n % 2 != 0:
        upper_half = numberset[(n // 2) + 1:]
    return median(upper_half)

def interquartilerange(quartile3: float, quartile1: float) -> float:
    return quartile3 - quartile1

def rangeofnumbers(numberset: list[float]) -> float:
    minnum = numberset[0]
    maxnum = numberset[-1]
    return maxnum - minnum

def modeofnumbers(numberset: list[float]) -> list[float]:
    frequencycount = collections.defaultdict(int)
    for number in numberset:
        frequencycount[number] += 1
    
    highestfrequency = max(frequencycount.values())
    modes = [num for num, freq in frequencycount.items() if freq == highestfrequency]

    return modes
    
def meanofnumbers(numberset: list[float]) -> float:
    val = 0
    for number in numberset:
        val += number
    return val / len(numberset)

if __name__ == '__main__':
    prompt = input('Enter the numbers separated by a space: ').split()
    data = [float(number) for number in prompt]
    data.sort()
    print(sorted(data))

    print(f'median is: {median(data)}')
    print(f'quartile1 is: {quartile1(data)}')
    print(f'quartile3 is: {quartile3(data)}')
    print(f'IQR is: {interquartilerange(quartile3(data), quartile1(data))}')
    print(f'range is: {rangeofnumbers(data)}')
    print(f'mode is: {modeofnumbers(data)}')
    print(f'mean is: {meanofnumbers(data)}')
