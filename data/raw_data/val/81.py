import sys
from triangle import Triangle
from func import solve

req = ['-a','-b','-c','-alpha','-beta','-gamma']
if __name__ == "__main__":
    available = sys.argv[1:]
    a_value,b_value,c_value,alpha_value,beta_value,gamma_value = None,None,None,None,None,None
    for i in req:
        if i in available:
            if i =='-a':
                a_value = float(available[available.index(i)+1])
            elif i=='-b':
                b_value = float(available[available.index(i)+1])
            elif i=='-c':
                c_value = float(available[available.index(i)+1])
            elif i=='-alpha':
                alpha_value = float(available[available.index(i)+1])
            elif i=='-beta':
                beta_value = float(available[available.index(i)+1])
            elif i=='-gamma':
                gamma_value = float(available[available.index(i)+1])
    
    call = Triangle()
    call.a=a_value
    call.b=b_value
    call.c=c_value
    call.alpha=alpha_value
    call.beta=beta_value
    call.gamma=gamma_value
    values = solve(call)
    # if call.a is not None and call.alpha is not None and call.beta is not None and call.gamma is not None:
    #     call.b= values[0]
    #     call.c = values[1]
    # if call.a is not None  and call.b is not None and call.gamma is not None:
    #     call.c=values
    # if call.a is not None and call.b is not None and call.c is not None:
    #     call.alpha=values[0]
    #     call.beta=values[1]
    #     call.gamma=values[2]
    
    print(call)
