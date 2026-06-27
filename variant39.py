#10cosX-0,1X^2=0    Решить уравнение с точностью до 0,01 для вариантов 26-50 методом бисекции отрезка и методом секущих.
"""
так как кос(х) всегда не больше 1, а -0.1*х**2 всегда отрицательно,
то при максимальном значении 10кос: f = 10 - 0.1*х**2,
таким образом нет смысла искать корни при 0.1*x**2 > 10, там функция всегда будет меньше нуля,
т.к. кос(х) и -0.1*х**2 ведут себя одинакого при х и -х, то аналогично с -10.
т.о. корни следует искать в интервале [-10, 10]
"""

from math import cos

def f(x):
    return 10*cos(x) - 0.1*x**2

# поиск подходящих интервалов
def interval_search(a, b, step = 1):
    res = []
    for i in range(a, b, step):
        if f(i)*f(i+step) < 0:
            res.append([i, i+step])
    return res

# метод бисекции отрезка
def bisection(a, b, accuracy = 0.01):
    x = (a+b)/2
    if b-a < 2*accuracy:
        return x
    else:
        if f(a)*f(x)<=0:
            return bisection(a, x, accuracy)
        else: return bisection(x, b, accuracy)

# метод секущих
def secant(x0, x1, accuracy = 0.01):
    x2 = x1 - (x1 - x0)/(f(x1)-f(x0)) * f(x1)
    if abs(x2 - x1) < accuracy:
        return x2
    else: return secant(x1, x2, accuracy)


res, res_secant = [], []
for i in interval_search(-10, 10):
    res.append(round(bisection(i[0], i[1]), 4))
    res_secant.append(round(secant(i[0], i[1]), 4))

print(f'{"результат решения уравнения методом бисекции отрезка:":<55} {res}')
print(f'{"результат решения уравнения методом секущих:":<55} {res_secant}')



# задание 2
# Решить систему линейных уравнений АХ=В с точностью до 0,01: для вариантов 31-40 методом Гаусса.

A = [
    [-9.11,  1.02, -0.73],
    [ 7.61,  6.25, -2.32],
    [-4.64,  1.13, -8.88]
]
B = [-1.25, 2.33, -3.75]

AB = [A[i] + [B[i]] for i in range(len(A))]
for k in range(len(AB)):
    for i in range(k + 1, len(AB)):
        factor = AB[i][k] / AB[k][k]
        AB[i] = [AB[i][j] - factor * AB[k][j] for j in range(len(AB[i]))]

X = [0.0] * len(AB)
for i in range(len(AB) - 1, -1, -1):
    s = sum(AB[i][j] * X[j] for j in range(i + 1, len(AB)))

    X[i] = (AB[i][-1] - s) / AB[i][i]

res = [round(x, 4) for x in X]
print(f'результат решения СЛАУ методом Гаусса: {res}')
