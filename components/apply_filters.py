from config import COLUMN


def apply_filters(df, filters):

    current_df = df.copy()
    filters = filters or {}

    # ==========================================
    # R/F
    # ==========================================

    rf_col = COLUMN.get("rf", "R/F")

    if filters.get("rf") is not None and rf_col in current_df.columns:

        current_df = current_df[
            current_df[rf_col]
            .astype(str)
            .str.strip()
            .str.upper()
            == str(filters["rf"]).strip().upper()
        ]


    # ==========================================
    # RLM
    # ==========================================

    if filters.get("rlm") is not None:

        current_df = current_df[
            current_df[COLUMN["rlm"]]
            .astype(str)
            .str.strip()
            == str(filters["rlm"]).strip()
        ]


    # ==========================================
    # LOCAM
    # ==========================================

    if filters.get("locam") is not None:

        current_df = current_df[
            current_df[COLUMN["locam"]]
            .astype(str)
            .str.strip()
            == str(filters["locam"]).strip()
        ]


    # ==========================================
    # CABANG
    # ==========================================

    if filters.get("cabang") is not None:

        current_df = current_df[
            current_df[COLUMN["cabang"]]
            .astype(str)
            .str.strip()
            == str(filters["cabang"]).strip()
        ]


    # ==========================================
    # BULAN GO
    # ==========================================

    if filters.get("bulan_go") is not None:

        current_df = current_df[
            current_df[COLUMN["bulan_go"]]
            .astype(str)
            .str.strip()
            .str.upper()
            == str(filters["bulan_go"]).strip().upper()
        ]


    # ==========================================
    # PROGRES (MULTI-SELECT / LIST)
    # ==========================================

    progress_col = COLUMN["progress"]
    selected_progres = filters.get("progres")

    if selected_progres and progress_col in current_df.columns:

        if isinstance(selected_progres, (list, tuple, set)):
            target_values = [
                str(item).strip().upper()
                for item in selected_progres
                if str(item).strip()
            ]
        else:
            target_values = [str(selected_progres).strip().upper()]

        if target_values:
            current_df = current_df[
                current_df[progress_col]
                .astype(str)
                .str.strip()
                .str.upper()
                .isin(target_values)
            ]


    return current_df