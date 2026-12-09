let
    Source = #table(
        type table [Month = text, Region = text, Category = text, Units = Int64.Type, Price = number, Cost = number],
        {
            {"2026-01", "Centro", "Hardware", 12, 120, 75},
            {"2026-01", "Norte", "Software", 19, 89, 29},
            {"2026-02", "Sur", "Servicios", 8, 220, 110},
            {"2026-02", "Centro", "Software", 15, 89, 29},
            {"2026-03", "Norte", "Hardware", 23, 120, 75},
            {"2026-03", "Sur", "Software", 14, 89, 29},
            {"2026-04", "Centro", "Servicios", 16, 220, 110},
            {"2026-04", "Norte", "Software", 21, 89, 29},
            {"2026-05", "Sur", "Hardware", 18, 120, 75},
            {"2026-05", "Centro", "Software", 25, 89, 29},
            {"2026-06", "Norte", "Servicios", 11, 220, 110},
            {"2026-06", "Sur", "Software", 28, 89, 29},
            {"2026-07", "Centro", "Hardware", 24, 120, 75},
            {"2026-07", "Norte", "Software", 31, 89, 29},
            {"2026-08", "Sur", "Servicios", 17, 220, 110},
            {"2026-08", "Centro", "Software", 29, 89, 29},
            {"2026-09", "Norte", "Hardware", 30, 120, 75},
            {"2026-09", "Sur", "Software", 34, 89, 29},
            {"2026-10", "Centro", "Servicios", 22, 220, 110},
            {"2026-10", "Norte", "Software", 36, 89, 29},
            {"2026-11", "Sur", "Hardware", 26, 120, 75},
            {"2026-11", "Centro", "Software", 38, 89, 29},
            {"2026-12", "Norte", "Servicios", 24, 220, 110},
            {"2026-12", "Sur", "Software", 40, 89, 29}
        }
    )
in
    Source
