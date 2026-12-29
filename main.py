"""Command-line example: stoichiometric methane/air."""

from core import EquilibriumConfig, solve_equilibrium


def main() -> None:
    for mode in ("HP", "UV", "TP", "SP"):
        cfg = EquilibriumConfig(
            "gri30.yaml", "CH4", "O2:1, N2:3.76", 1.0,
            2000.0 if mode == "TP" else 298.15, 101325.0, mode,
        )
        r = solve_equilibrium(cfg)
        top = ", ".join(f"{k}={v:.4f}" for k, v in list(r["mole_fractions"].items())[:4])
        print(f"{mode}: T={r['T_eq']:.1f} K  P={r['P_eq'] / 1e5:.3f} bar  "
              f"gamma={r['gamma']:.3f}  [{r['solver']}]\n    {top}")
        for warning in r["warnings"]:
            print(f"    warning: {warning}")


if __name__ == "__main__":
    main()
