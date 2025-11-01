from typing import Dict
import sys


class AppActions:
    def _actions_execution_step(self, algorithm_choice: str):
        """Exécute l'algorithme sélectionné et affiche les résultats"""
        try:
            if algorithm_choice == "4":  # Comparaison complète
                self._run_comparison()
            else:
                self._run_single_algorithm(algorithm_choice)
        except MemoryError:
            self.view.display_error("Mémoire insuffisante pour ce dataset")
        except Exception as e:
            self.view.display_error(f"Erreur d'exécution: {str(e)}")

    def _run_single_algorithm(self, algorithm_choice: str):
        """Exécute un algorithme unique"""
        algorithms = {
            "1": ("Force Brute", self.brute_force.solve),
            "2": ("Programmation Dynamique", self.optimized_solver.solve_dynamic_programming),
            "3": ("Algorithme Glouton", self.optimized_solver.solve_greedy),
        }

        algo_name, solver_func = algorithms[algorithm_choice]
        self.view.display_processing(algo_name, len(self.current_actions))
        result = solver_func(self.current_actions)
        next_action = self.view.display_results(result, export_option=True)
        self._handle_next_action(next_action, result)

    def _run_comparison(self):
        """Exécute et compare tous les algorithmes"""
        self.view.display_processing("Comparaison Complète", len(self.current_actions))

        results = self.comparator.compare_algorithms(
            self.current_actions, use_optimized_brute_force=True
        )

        report = self.comparator.generate_comparison_report(results)
        next_action = self.view.display_comparison(results, report)
        self._handle_next_action_comparison(next_action, results)

    def _handle_next_action(self, next_action: str, result):
        """Gère l'action suivante après affichage des résultats"""
        if next_action == "e":
            self._export_results_single(result)
        elif next_action == "f":
            self.current_actions = []
            self.current_filename = ""
        elif next_action == "q":
            self.view.display_goodbye()
            sys.exit(0)

    def _handle_next_action_comparison(self, next_action: str, results: Dict):
        """Gère l'action suivante après comparaison"""
        if next_action == "e":
            self._export_results_comparison(results)
        elif next_action == "f":
            self.current_actions = []
            self.current_filename = ""
        elif next_action == "q":
            self.view.display_goodbye()
            sys.exit(0)

    def _export_results_single(self, result):
        """Exporte les résultats d'un seul algorithme"""
        export_config = self.view.display_export_options(
            f"resultat_{self.current_filename.replace('.csv', '')}_{result.algorithm_name}"
        )
        if export_config["confirmed"]:
            export_data = {result.algorithm_name: result}
            self._perform_export(export_data, export_config)

    def _export_results_comparison(self, results: Dict):
        """Exporte les résultats de comparaison"""
        export_config = self.view.display_export_options(
            f"comparaison_{self.current_filename.replace('.csv', '')}"
        )
        if export_config["confirmed"]:
            self._perform_export(results, export_config)

    def _perform_export(self, results: Dict, export_config: Dict):
        """Effectue l'export selon la configuration"""
        try:
            export_data = self.results_presenter.generate_export_data(results)
            exported_files = []

            for format_type in export_config["formats"]:
                if format_type == "csv":
                    files = self.results_presenter.export_to_csv(
                        export_data, export_config["filename"]
                    )
                    exported_files.extend(files)
                elif format_type == "excel":
                    files = self.results_presenter.export_to_excel(
                        export_data, export_config["filename"]
                    )
                    exported_files.extend(files)

            self.view.display_export_result(exported_files, True)
        except Exception as e:
            self.view.display_export_result([], False)
            self.view.display_error(f"Erreur lors de l'export: {str(e)}")

    def _handle_graceful_exit(self):
        """Gère une interruption propre du programme"""
        print("\n\nInterruption de l'application...")
        self.view.display_goodbye()

    def _handle_error(self, error: Exception):
        """Gère les erreurs non capturées"""
        print(f"\n❌ Erreur critique: {str(error)}")
        print("L'application va se fermer.")
        sys.exit(1)


