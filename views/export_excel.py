import os
from typing import Dict, Any, List
import pandas as pd


def export_to_excel(export_data: Dict[str, Any], base_filename: str, output_folder: str) -> List[str]:
    filename = f"{base_filename}.xlsx"
    filepath = os.path.join(output_folder, filename)

    with pd.ExcelWriter(filepath, engine="openpyxl") as writer:
        summary_data = []
        for algo_name, algo_data in export_data["summary"].items():
            summary_data.append({
                "Algorithme": algo_name,
                "Profit Total (F CFA)": algo_data["total_profit"],
                "Coût Total (F CFA)": algo_data["total_cost"],
                "Utilisation Budget (%)": algo_data["budget_utilization_percent"],
                "Temps Execution (s)": algo_data["execution_time_seconds"],
                "Nombre d'Actions": algo_data["number_of_actions"],
            })

        if summary_data:
            pd.DataFrame(summary_data).to_excel(writer, sheet_name="Résumé", index=False)

        for algo_name, algo_data in export_data["detailed_results"].items():
            if algo_data["actions"]:
                actions_df = pd.DataFrame(algo_data["actions"])
                sheet_name = f"{algo_name[:25]}"
                actions_df.to_excel(writer, sheet_name=sheet_name, index=False)

        metadata_df = pd.DataFrame([export_data["metadata"]])
        metadata_df.to_excel(writer, sheet_name="Métadonnées", index=False)

    return [filepath]


