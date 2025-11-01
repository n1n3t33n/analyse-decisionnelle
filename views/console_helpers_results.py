import os


def show_results(colorize, result):
    os.system('cls' if os.name == 'nt' else 'clear')
    print(colorize("📈 RÉSULTATS", "green"))
    print("─" * 60)
    print(f"Algorithme: {colorize(result.algorithm_name, 'bold')}")
    print(f"💰 Profit: {colorize(f'{result.total_profit:,.2f} F CFA', 'green')}")
    print(f"💵 Coût: {result.total_cost:,.2f} F CFA")
    print(f"🎯 Budget utilisé: {result.budget_utilization:.1f}%")
    print(f"⏱️ Temps: {result.execution_time:.3f}s")
    print(f"📊 Actions: {len(result.portfolio.actions)}")
    if result.portfolio.actions:
        print(f"\n{colorize('🛒 ACTIONS SÉLECTIONNÉES:', 'cyan')}")
        for action in result.portfolio.get_actions_sorted_by_name():
            profit = action.profit_amount
            print(f"  • {action.name:20} {action.price:>10,.0f} F CFA +{profit:>8,.0f} F CFA")


def show_comparison(colorize, results, report):
    os.system('cls' if os.name == 'nt' else 'clear')
    print(colorize("📊 COMPARAISON DES ALGORITHMES", "cyan"))
    print("─" * 60)
    best_algo = report.get('best_algorithm')
    comparison = report.get('comparison', {})
    for algo_name, data in comparison.items():
        if algo_name not in results or not results[algo_name]:
            continue
        is_best = algo_name == best_algo
        color = 'green' if is_best else 'reset'
        best_icon = " 🏆" if is_best else ""
        print(f"{colorize(algo_name, color)}{best_icon}:")
        print(f"  Profit: {data['profit']:>10,.0f} F CFA")
        print(f"  Temps:  {data['execution_time']:>8.3f}s")
        print(f"  Actions: {data['actions_count']:>7}")
        print()


def show_next_options(colorize, export_option: bool) -> str:
    print(f"\n{colorize('➡️ ACTIONS SUIVANTES:', 'bold')}")
    print("  R - Recommencer avec le même fichier")
    print("  F - Choisir un autre fichier")
    if export_option:
        print("  E - Exporter les résultats")
    print("  Q - Quitter l'application")
    while True:
        choice = input(f"\n{colorize('Votre choix: ', 'bold')}").strip().lower()
        if choice in ['r', 'f', 'q'] or (export_option and choice == 'e'):
            return choice
        print(colorize("❌ Choix invalide", "red"))


def show_export_options(colorize, default_name: str) -> dict:
    os.system('cls' if os.name == 'nt' else 'clear')
    print(colorize("💾 EXPORT DES RÉSULTATS", "cyan"))
    print("─" * 60)
    print("1. CSV (recommandé)")
    print("2. Excel")
    print("3. Les deux formats")
    format_choice = input(f"\n{colorize('Format (1-3): ', 'bold')}").strip()
    formats_map = {'1': ['csv'], '2': ['excel'], '3': ['csv', 'excel']}
    filename = input(f"{colorize('Nom du fichier (Entrée pour défaut): ', 'bold')}").strip() or default_name
    confirm = input(f"{colorize('Confirmer (O/N): ', 'bold')}").strip().lower()
    return {
        'formats': formats_map.get(format_choice, ['csv']),
        'filename': filename,
        'confirmed': confirm in ['o', 'oui', 'y', 'yes']
    }


def show_export_result(colorize, file_paths, success: bool):
    if success:
        print(f"\n{colorize('✅ Export réussi!', 'green')}")
        for path in file_paths:
            print(f"  📄 {path}")
    else:
        print(f"\n{colorize('❌ Export échoué', 'red')}")
    input(f"\n{colorize('↵ Continuer...', 'cyan')}")


