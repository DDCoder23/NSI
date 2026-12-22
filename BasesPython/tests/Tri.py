def trier(t):
    n = len(t)
    for i in range(n-1):
        j = i+1
        min = t[j]
        for k in range(i+1, n):
            if t[k] < min:
                j = k
                min = t[k]
        t[i], t[j] = t[j], t[i]
    return t
