import streamlit as st

from config import COLUMN


# ==========================================================
# BULAN
# ==========================================================

MONTHS = [
    "JANUARI",
    "FEBRUARI",
    "MARET",
    "APRIL",
    "MEI",
    "JUNI",
    "JULI",
    "AGUSTUS",
    "SEPTEMBER",
    "OKTOBER",
    "NOVEMBER",
    "DESEMBER"
]


# ==========================================================
# HELPER OPSI BERSIH
# ==========================================================

def _clean_options(series):

    values = (
        series
        .dropna()
        .astype(str)
        .str.strip()
        .unique()
    )

    return sorted(
        [
            val
            for val in values
            if val and val.upper() not in ["NAN", "NONE", "NULL"]
        ]
    )


# ==========================================================
# PROGRESS FILTERS
# ==========================================================

def progress_filters(df):

    current_df = df.copy()

    col1, col2, col3, col4, col5, col6 = st.columns(6)


    # ==========================================
    # R/F (MENGGANTIKAN POSISI BULAN KPI)
    # ==========================================

    rf_col = COLUMN.get("rf", "R/F")

    with col1:

        rf_options = (
            _clean_options(current_df[rf_col])
            if rf_col in current_df.columns
            else ["R", "F"]
        )

        rf = st.selectbox(
            "R/F",
            options=rf_options,
            index=None,
            placeholder="R/F",
            key="rf_filter"
        )

    if rf is not None and rf_col in current_df.columns:

        current_df = current_df[
            current_df[rf_col]
            .astype(str)
            .str.strip()
            .str.upper()
            == str(rf).strip().upper()
        ]


    # ==========================================
    # RLM
    # ==========================================

    with col2:

        rlm = st.selectbox(
            "RLM",
            options=_clean_options(current_df[COLUMN["rlm"]]),
            index=None,
            placeholder="RLM",
            key="rlm_filter"
        )

    if rlm is not None:

        current_df = current_df[
            current_df[COLUMN["rlm"]]
            .astype(str)
            .str.strip()
            == str(rlm).strip()
        ]


    # ==========================================
    # LOCAM
    # ==========================================

    with col3:

        locam = st.selectbox(
            "LOCAM",
            options=_clean_options(current_df[COLUMN["locam"]]),
            index=None,
            placeholder="LOCAM",
            key="locam_filter"
        )

    if locam is not None:

        current_df = current_df[
            current_df[COLUMN["locam"]]
            .astype(str)
            .str.strip()
            == str(locam).strip()
        ]


    # ==========================================
    # CABANG
    # ==========================================

    with col4:

        cabang = st.selectbox(
            "CABANG",
            options=_clean_options(current_df[COLUMN["cabang"]]),
            index=None,
            placeholder="CABANG",
            key="cabang_filter"
        )

    if cabang is not None:

        current_df = current_df[
            current_df[COLUMN["cabang"]]
            .astype(str)
            .str.strip()
            == str(cabang).strip()
        ]


    # ==========================================
    # BULAN GO
    # ==========================================

    with col5:

        available_bulan = set(
            current_df["BULAN GO"]
            .dropna()
            .astype(str)
            .str.strip()
            .str.upper()
            .unique()
        )

        bulan_options = [
            bulan
            for bulan in MONTHS
            if bulan in available_bulan
        ]

        bulan_go = st.selectbox(
            "BULAN GO",
            options=bulan_options,
            index=None,
            placeholder="BULAN GO",
            key="bulan_go_filter"
        )

    if bulan_go is not None:

        current_df = current_df[
            current_df["BULAN GO"]
            .astype(str)
            .str.strip()
            .str.upper()
            == str(bulan_go).strip().upper()
        ]


    # ==========================================
    # PROGRES (MULTI-SELECT)
    # ==========================================

    with col6:

        progres = st.multiselect(
            "PROGRES",
            options=_clean_options(current_df[COLUMN["progress"]]),
            default=[],
            placeholder="PROGRES",
            key="progres_filter"
        )

    if progres:

        normalized_progres = [
            str(item).strip().upper()
            for item in progres
        ]

        current_df = current_df[
            current_df[COLUMN["progress"]]
            .astype(str)
            .str.strip()
            .str.upper()
            .isin(normalized_progres)
        ]


    # ==========================================
    # RETURN FILTER
    # ==========================================

    return {
        "rf": rf,
        "rlm": rlm,
        "locam": locam,
        "cabang": cabang,
        "bulan_go": bulan_go,
        "progres": progres
    }