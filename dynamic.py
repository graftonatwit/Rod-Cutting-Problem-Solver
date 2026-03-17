import sys

    
def memoized_cut_rod_aux (p, n, r):
    if r[n] >= 0:
        return r[n]
    if (n == 0):
        q = 0
    else:
        q = -sys.maxsize
        for i in range (1, n+1):
            q = max(q, p[i] + memoized_cut_rod_aux (p, n-i, r))
    r[n] = q
    return q
def memoized_cut_rod(p, n):
    r = [-sys.maxsize] * (n + 1)
    return memoized_cut_rod_aux(p, n, r)

def bottom_up_cut_rod (p,n):
    r = [0] * (n+1)
    for j in range (1, n+1):
        q = -sys.maxsize
        
        for i in range(1, j+1):
            q = max(q, p[i] + r[j-1])
        r[j] = q
    return r[n]

def extended_bottom_up_cut_rod ( p,n):
    r = [0] * (n+1)
    s = [0] * (n+1)
    for j in range(1, n+1):
        q = -sys.maxsize
        for i in range(1, j+1):  
            if q < p[i]+r[j - i]:  
                q = p[i]+r[j - i]
                s[j] = i
        r[j] = q
    return r,s

def rod_cutting_cost (prices, n, c):
    r = [0] * (n+1)
    for i in range (1, n+1):
        max_rev = -sys.maxsize
        for j in range (1, i+1):
            if (j< len(prices)):
                if (i-j > 0):
                    cut_cost = c
                else:
                    cut_cost = 0
            max_rev = max(max_rev, prices[j] + r[i-j] - cut_cost)
        r[i] = max_rev
    return r[n]

#prices = [0, 1, 5, 8, 7]
#print(rod_cutting_cost(prices, 4, 3))
def rod_cutting_limited(prices, n, k):
    r = [[0]*(k + 1) for _ in range(n+1)]
    for len in range(1, n+1):
        for cuts in range(0, k + 1):
            max_revenue = -sys.maxsize
            for cut_position in range(1,len+1):
                if cuts > 0:
                    max_rev = max(max_revenue, prices[cut_position]+ r[len - cut_position][cuts-1])
                else:
                    max_revenue = prices[len]
            r[len][cuts] = max_revenue
    return r[n][k]
prices = [0, 1, 5, 8, 9]
print(rod_cutting_limited(prices, 4, 1))  
print(rod_cutting_limited(prices, 4, 2)) 
prices = [0, 1, 5, 8, 7]
print(rod_cutting_limited(prices, 4, 0))