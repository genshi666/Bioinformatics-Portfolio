def multiply(a,b):
    answer = a * b
    return answer


def hello_name(name='you'):
    return "Hello, " + name + "!"


def less_than_ten(list):
    ans = []
    for i in list:
        if i < 10:
            ans.append(i)
    return ans
