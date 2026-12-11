import pandas as pd


def _normalize_tahapan(value):
    if value is None:
        return ""
    try:
        if pd.isna(value):
            return ""
    except Exception:
        pass
    return " ".join(str(value).upper().split())


def get_tahapan_style(tahapan_value):
    val = _normalize_tahapan(tahapan_value)

    # 1. GO -> Biru (#4285f4), font hitam (#000000), bold
    if val == "GO":
        return (
            "background-color: #4285f4; "
            "color: #000000; "
            "font-weight: bold;"
        )

    # 2. Hijau (#00b050), font hitam (#000000), bold
    if val in {
        "SERAH TERIMA PROJECT",
        "RENOVASI",
        "NOTARIS",
        "RENCANA NOTARIS",
        "IZIN",
        "PROPOSAL ACC",
    }:
        return (
            "background-color: #00b050; "
            "color: #000000; "
            "font-weight: bold;"
        )

    # 3. Kuning (#ffff00), font hitam (#000000), bold
    if val in {
        "PROP HO - DIREKSI",
        "PROP HO - AUDIT",
        "PROP HO - LOC",
        "PANEL FINAL OK",
    }:
        return (
            "background-color: #ffff00; "
            "color: #000000; "
            "font-weight: bold;"
        )

    # 4. Cokelat Tua / Dark Orange (#783f04), font putih (#ffffff), bold
    if val in {
        "PANEL FINAL NOTE",
        "SIAP PANEL FINAL",
        "PANEL BISNIS OK",
        "PANEL BISNIS NOTE",
        "SIAP PANEL BISNIS",
        "RAB",
        "LAYOUT HO",
        "LAYOUT CABANG",
        "UKUR",
        "OTS LOCAM OK",
        "BELUM OTS LOCAM",
        "SPTILOK",
        "SATILOK",
        "ULOK OTS LOCMAN",
        "ULOK FINDER",
    }:
        return (
            "background-color: #783f04; "
            "color: #ffffff; "
            "font-weight: bold;"
        )

    return ""


def style_nama_proposal_column(df):
    def _apply_row(row):
        style = get_tahapan_style(row.get("TAHAPAN", ""))
        return [
            style if col == "NAMA PROPOSAL" else ""
            for col in row.index
        ]

    return df.style.apply(_apply_row, axis=1)