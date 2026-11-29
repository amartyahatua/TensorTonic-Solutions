import numpy as np

def majority_classifier(y_train: list, X_test: list) -> np.ndarray:
    """
    Returns a one-dimensional NumPy array.
    """
    # Write code here
    class_dict = {}
    result = []
    for cls in y_train:
        if cls not in class_dict:
            class_dict[cls] = 1
        else:
            class_dict[cls] += 1
    max_val = max(class_dict.values())
    top_items = {k: v for k, v in class_dict.items() if v == max_val}
    
    
    # print("top_items -->",top_items)
    # print("max_value-->", max_value)
    result.append(list(top_items.keys())[0])
    final_result=[result[0]]*len(X_test)
    return final_result
    
    