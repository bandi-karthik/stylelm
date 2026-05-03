    if not same:
        return base 
    
    same.sort(key = lambda x:-x[0])
    top = same[:30]
    
    w_sum = 0.0
    w_tot = 0.0
    
    for i,j in top:
        w_sum = w_sum + (i*j)
        w_tot = w_tot + abs(i)
        
    
    if w_tot ==0:
        return base 
    
    final_ans = w_sum/w_tot
    return max(1.0, min(5.0, final_ans))
