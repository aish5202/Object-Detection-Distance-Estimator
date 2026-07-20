"""
utils/report.py

Turns a list of detection dicts (from utils.detector.detect_objects) into
a display-ready dataframe, a downloadable CSV, and summary statistics.
"""

import numpy as np
import pandas as pd


def create_dataframe(detections: list) -> pd.DataFrame:
    """
    Converts detection dicts into a display-friendly pandas DataFrame.

    Parameters
    ----------
    detections : list[dict]
        Items shaped like the output of utils.detector.detect_objects().

    Returns
    -------
    pd.DataFrame
        Columns: Object, Confidence (%), Distance (m), Box Width (px), BBox
    """
    if not detections:
        return pd.DataFrame(
            columns=["Object", "Confidence (%)", "Distance (m)", "Box Width (px)", "BBox"]
        )

    rows = []
    for d in detections:
        rows.append(
            {
                "Object": d.get("class_name", "unknown"),
                "Confidence (%)": d.get("confidence", 0.0),
                "Distance (m)": d.get("distance", 0.0),
                "Box Width (px)": d.get("box_width", 0.0),
                "BBox": d.get("bbox", ""),
            }
        )

    return pd.DataFrame(rows)


def dataframe_to_csv(df: pd.DataFrame) -> bytes:
    """Encodes a dataframe as UTF-8 CSV bytes, ready for st.download_button."""
    return df.to_csv(index=False).encode("utf-8")


def summary_statistics(detections: list) -> dict:
    """
    Computes summary statistics for a set of detections.

    Returns
    -------
    dict
        total_objects, unique_categories, average_confidence,
        average_distance, closest_object, highest_confidence_object
    """
    if not detections:
        return {
            "total_objects": 0,
            "unique_categories": 0,
            "average_confidence": 0.0,
            "average_distance": 0.0,
            "closest_object": None,
            "highest_confidence_object": None,
        }

    confidences = [d["confidence"] for d in detections]
    distances = [d["distance"] for d in detections]
    class_names = [d["class_name"] for d in detections]

    closest = min(detections, key=lambda d: d["distance"])
    most_confident = max(detections, key=lambda d: d["confidence"])

    return {
        "total_objects": len(detections),
        "unique_categories": len(set(class_names)),
        "average_confidence": round(float(np.mean(confidences)), 2),
        "average_distance": round(float(np.mean(distances)), 2),
        "closest_object": {
            "class_name": closest["class_name"],
            "distance": closest["distance"],
        },
        "highest_confidence_object": {
            "class_name": most_confident["class_name"],
            "confidence": most_confident["confidence"],
        },
    }
