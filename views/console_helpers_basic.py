import os


def show_welcome(colorize):
    os.system('cls' if os.name == 'nt' else 'clear')
    print(colorize("╔══════════════════════════════════════════════════════════════╗", "cyan"))
    print(colorize("║                OPTIMISATEUR D'INVESTISSEMENT                ║", "cyan"))
    print(colorize("╚══════════════════════════════════════════════════════════════╝", "cyan"))
    print(f"\n{colorize('🎯 Maximisez vos profits avec nos algorithmes avancés', 'bold')}")
    print(f"💰 Budget: 500,000 F CFA | ⏰ Horizon: 2 ans")
    input(f"\n{colorize('↵ Appuyez sur Entrée pour commencer...', 'cyan')}")


def show_file_selection(colorize, available_files, file_info) -> int:
    os.system('cls' if os.name == 'nt' else 'clear')
    print(colorize("📁 CHOIX DU FICHIER DE DONNÉES", "cyan"))
    print("─" * 60)
    for i, filename in enumerate(available_files, 1):
        count = file_info.get(filename, 0)
        icon = "✅" if count > 0 else "❌"
        print(f"{i}. {filename} {icon} {count} actions")
    while True:
        choice = input(f"\n{colorize(f'Choix (1-{len(available_files)}) ou Q: ', 'bold')}").strip().lower()
        if choice in ['q', 'quit']:
            return -1
        try:
            choice_num = int(choice)
            if 1 <= choice_num <= len(available_files):
                return choice_num - 1
        except ValueError:
            pass
        print(colorize("❌ Choix invalide", "red"))


def show_loading_info(colorize, filename: str, action_count: int, errors):
    print(f"\n{colorize('✅ Chargement réussi!', 'green')}")
    print(f"📊 Fichier: {filename} | Actions valides: {action_count}")
    if errors:
        print(f"{colorize('⚠ Avertissements:', 'yellow')}")
        for error in errors[:3]:
            print(f"  • {error}")
    input(f"\n{colorize('↵ Continuer...', 'cyan')}")


def show_algorithm_selection(colorize, action_count: int) -> str:
    os.system('cls' if os.name == 'nt' else 'clear')
    print(colorize("🧠 CHOIX DE L'ALGORITHME", "cyan"))
    print(f"📊 {action_count} actions à analyser")
    print("─" * 60)
    algorithms = [
        ("1", "Force Brute", "Solution optimale", "🔍"),
        ("2", "Programmation Dynamique", "Optimal + Rapide", "⚡"),
        ("3", "Algorithme Glouton", "Très rapide", "🚀"),
        ("4", "Comparaison complète", "Tous les algorithmes", "📊"),
    ]
    for key, name, desc, icon in algorithms:
        print(f"{key}. {icon} {name:25} {desc}")
    while True:
        choice = input(f"\n{colorize('Choix (1-4): ', 'bold')}").strip()
        if choice in ['1', '2', '3', '4']:
            return choice
        print(colorize("❌ Choix invalide", "red"))


def show_processing(colorize, algorithm: str, total_actions: int):
    os.system('cls' if os.name == 'nt' else 'clear')
    print(colorize("🔄 CALCUL EN COURS", "yellow"))
    print("─" * 60)
    print(f"Algorithme: {algorithm}")
    print(f"Actions: {total_actions}")
    print(f"\n{colorize('⏳ Patientez pendant le calcul...', 'yellow')}")


def show_error(colorize, message: str):
    print(f"\n{colorize('❌ ' + message, 'red')}")
    input(f"{colorize('↵ Continuer...', 'cyan')}")


def show_goodbye(colorize):
    os.system('cls' if os.name == 'nt' else 'clear')
    print(colorize("👋 MERCI D'AVOIR UTILISÉ NOTRE APPLICATION!", "green"))
    print(f"\n{colorize('À bientôt pour de nouvelles optimisations! 🎯', 'cyan')}")


