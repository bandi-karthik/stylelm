from typing import List


def compute_column_means(matrix: List[List[float]]) -> List[float]:
    row_count = len(matrix)
    column_count = len(matrix[0])

    means = []
    for column_index in range(column_count):
        column_total = sum(row[column_index] for row in matrix)
        means.append(column_total / row_count)

    return means


def center_matrix(matrix: List[List[float]], means: List[float]) -> List[List[float]]:
    centered_rows = []

    for row in matrix:
        centered_row = []
        for column_index, value in enumerate(row):
            centered_row.append(value - means[column_index])
        centered_rows.append(centered_row)

    return centered_rows


def compute_covariance_matrix(x: List[List[float]]) -> List[List[float]]:
    """Compute the sample covariance matrix for a two-dimensional dataset."""
    row_count = len(x)
    column_count = len(x[0])
    column_means = compute_column_means(x)
    centered_data = center_matrix(x, column_means)

    covariance_matrix = []
    for first_column in range(column_count):
        covariance_row = []
        for second_column in range(column_count):
            covariance_sum = sum(
                row[first_column] * row[second_column]
                for row in centered_data
            )
            covariance_row.append(covariance_sum / (row_count - 1))
        covariance_matrix.append(covariance_row)

    return covariance_matrix
