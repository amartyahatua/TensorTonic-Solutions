import numpy as np

def classification_metrics(y_true: list[int], y_pred: list[int], average: str = "micro", pos_label: int = 1) -> dict:
    """
    Returns a dictionary containing accuracy, precision, recall, and f1. Rounding to six decimals is optional.
    """
    y_true = np.asarray(y_true)
    y_pred = np.asarray(y_pred)

    if y_true.shape != y_pred.shape:
        raise ValueError(f"Shape mismatch: y_true {y_true.shape} != y_pred {y_pred.shape}")

    if y_true.size == 0:
        return {"accuracy": 0.0, "precision": 0.0, "recall": 0.0, "f1": 0.0}

    accuracy_avg = float(np.mean(y_true == y_pred))

    if average == "binary":
        all_class = [pos_label]
    else:
        all_class = np.unique(np.concatenate([y_true, y_pred]))

    TP_List, FP_List, FN_List, support_List = [], [], [], []
    for clas in all_class:
        mask = (y_true == clas)
        TP_List.append(int(np.sum(y_true[mask] == y_pred[mask])))
        FP_List.append(int(np.sum(y_pred[~mask] == clas)))
        FN_List.append(int(np.sum(y_true[mask] != y_pred[mask])))
        support_List.append(int(np.sum(mask)))

    def safe_div(num: float, den: float) -> float:
        return float(num / den) if den > 0 else 0.0

    if average in ("micro", "binary"):
        tp, fp, fn = sum(TP_List), sum(FP_List), sum(FN_List)
        precision_avg = safe_div(tp, tp + fp)
        recall_avg = safe_div(tp, tp + fn)
        f1_score_avg = safe_div(2 * precision_avg * recall_avg, precision_avg + recall_avg)
    elif average in ("macro", "weighted"):
        precision, recall, f1_score = [], [], []
        for tp, fp, fn in zip(TP_List, FP_List, FN_List):
            p = safe_div(tp, tp + fp)
            r = safe_div(tp, tp + fn)
            f1 = safe_div(2 * p * r, p + r)
            precision.append(p)
            recall.append(r)
            f1_score.append(f1)

        if average == "macro":
            n = len(all_class)
            precision_avg = safe_div(sum(precision), n)
            recall_avg = safe_div(sum(recall), n)
            f1_score_avg = safe_div(sum(f1_score), n)
        else:
            total_support = sum(support_List)
            precision_avg = safe_div(sum(p * s for p, s in zip(precision, support_List)), total_support)
            recall_avg = safe_div(sum(r * s for r, s in zip(recall, support_List)), total_support)
            f1_score_avg = safe_div(sum(f * s for f, s in zip(f1_score, support_List)), total_support)
    else:
        raise ValueError(f"Unsupported average mode: {average!r}")

    return {
        "accuracy": float(accuracy_avg),
        "precision": float(precision_avg),
        "recall": float(recall_avg),
        "f1": float(f1_score_avg),
    }
