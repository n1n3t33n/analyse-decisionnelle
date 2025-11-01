from datetime import datetime


def generate_comparison_report(results) -> str:
    report_lines = []
    report_lines.append("=" * 70)
    report_lines.append("RAPPORT DE COMPARAISON DES ALGORITHMES")
    report_lines.append("=" * 70)
    report_lines.append(f"Généré le: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    report_lines.append("")

    best_profit = 0
    best_algorithm = None
    for algo_name, result in results.items():
        if result and result.total_profit > best_profit:
            best_profit = result.total_profit
            best_algorithm = algo_name

    report_lines.append("RÉSULTATS PAR ALGORITHME:")
    report_lines.append("-" * 70)
    for algo_name, result in results.items():
        if result is None:
            continue
        is_best = algo_name == best_algorithm
        best_indicator = " (MEILLEUR)" if is_best else ""
        report_lines.append(f"{algo_name.upper()}{best_indicator}:")
        report_lines.append(f"  Profit total: {result.total_profit:,.2f} F CFA")
        report_lines.append(f"  Coût total: {result.total_cost:,.2f} F CFA")
        report_lines.append(f"  Budget utilisé: {result.budget_utilization:.1f}%")
        report_lines.append(f"  Temps d'exécution: {result.execution_time:.4f} secondes")
        report_lines.append(f"  Nombre d'actions: {len(result.portfolio.actions)}")
        report_lines.append("")

    if best_algorithm and len([r for r in results.values() if r]) > 1:
        report_lines.append("ANALYSE COMPARATIVE:")
        report_lines.append("-" * 70)
        best_result = results[best_algorithm]
        report_lines.append(f"Algorithme optimal: {best_algorithm.upper()}")
        report_lines.append(f"Profit de référence: {best_result.total_profit:,.2f} F CFA")
        report_lines.append("")
        for algo_name, result in results.items():
            if result and algo_name != best_algorithm:
                profit_ratio = (result.total_profit / best_profit) * 100
                time_ratio = result.execution_time / best_result.execution_time
                report_lines.append(f"{algo_name.upper()}:")
                report_lines.append(f"  Profit relatif: {profit_ratio:.1f}% du meilleur")
                report_lines.append(f"  Temps relatif: {time_ratio:.1f}x plus {'lent' if time_ratio > 1 else 'rapide'}")
                report_lines.append("")

    return "\n".join(report_lines)


