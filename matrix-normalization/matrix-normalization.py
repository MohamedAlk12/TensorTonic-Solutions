import numpy as np

def matrix_normalization(matrix: list, axis: int = None, norm_type: str = 'l2') -> np.ndarray:
    """
    Normalise une matrice 2D selon l'axe et le type de norme spécifiés ('l1', 'l2', 'max').
    """
    arr = np.asarray(matrix, dtype=float)
    
    if norm_type == 'l2':
        norm = np.sqrt(np.sum(arr ** 2, axis=axis, keepdims=True))
    elif norm_type == 'l1':
        norm = np.sum(np.abs(arr), axis=axis, keepdims=True)
    elif norm_type == 'max':
        norm = np.max(np.abs(arr), axis=axis, keepdims=True)
    else:
        raise ValueError(f"Type de norme non supporté : {norm_type}")
    
    # Évite la division par zéro : si norm == 0, on divise par 1 (les zéros restent 0)
    safe_norm = np.where(norm == 0, 1.0, norm)
    
    return arr / safe_norm