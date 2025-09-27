def evaluate_model(user_item_matrix):
    sparsity = 1.0 - (user_item_matrix.astype(bool).sum().sum() / user_item_matrix.size)
    print(f"Разреженность матрицы: {sparsity:.2f}")
