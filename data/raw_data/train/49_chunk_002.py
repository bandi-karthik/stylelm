# ------------------- Question 2 ------------------- #
def compute_covariance_matrix(x: List[List[float]]) -> List[List[float]]:
    # x is matrix of size n x m
    # Return the covariance matrix of x
    # as the sample input is list inside a list
    # x = [
    # [4.0, 2.0, 0.6],
    # [4.2, 2.1, 0.59],
    # [3.9, 2.0, 0.58],
    # [4.3, 2.1, 0.62],
    # [4.1, 2.2, 0.63] ]

    rows = len(x) # 5
    columns = len(x[0]) # 3
    
    # getting mean by sum of number and its average
    mean =[]
    for i in range(columns): # 0 1 2
        initial_mean=0
        for j in range(rows): # 0 1 2 3 4
            initial_mean = initial_mean + x[j][i]
        mean.append(initial_mean/rows)

    #subtracting mean from each value.

    for i in range(columns): # 0 1 2
        for j in range(rows): # 0 1 2 3 4
            x[j][i] = x[j][i]- mean[i]

    x_cov = []

    for i in range(columns): # 0 1 2
        inner_list = []
        for j in range(columns): # 0 1 2 
            row_values = 0
            for k in range(rows): # 0 1 2 3 4
                row_values += x[k][i] * x[k][j]
            inner_list.append(row_values/(rows-1))
        
        x_cov.append(inner_list)
    return x_cov
