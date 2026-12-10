from pathlib import Path
import time
import tomllib
import requests
import streamlit as st


SYNC_STEPS = [
    ("syncMaster", "1/3 Menjalankan syncMaster..."),
    ("copyMaster", "2/3 Menjalankan copyMaster (±3–4 menit)..."),
    ("copyProgresLocamNew", "3/3 Menjalankan copyProgresLocamNew..."),
]


def _resolve_apps_script_url(explicit_url: str | None = None) -> str:
    if explicit_url and str(explicit_url).strip():
        return str(explicit_url).strip()

    try:
        val = st.secrets.get("APPS_SCRIPT_URL")
        if isinstance(val, str) and val.strip():
            return val.strip()
    except Exception:
        pass

    try:
        for _, section_val in st.secrets.items():
            if hasattr(section_val, "get"):
                nested = section_val.get("APPS_SCRIPT_URL")
                if isinstance(nested, str) and nested.strip():
                    return nested.strip()
    except Exception:
        pass

    candidate_paths = [
        Path.cwd() / ".streamlit" / "secrets.toml",
        Path(__file__).resolve().parent.parent / ".streamlit" / "secrets.toml",
    ]
    for path in candidate_paths:
        if path.exists():
            try:
                data = tomllib.loads(path.read_text(encoding="utf-8"))
                direct = data.get("APPS_SCRIPT_URL")
                if isinstance(direct, str) and direct.strip():
                    return direct.strip()
                for _, v in data.items():
                    if isinstance(v, dict):
                        nested = v.get("APPS_SCRIPT_URL")
                        if isinstance(nested, str) and nested.strip():
                            return nested.strip()
            except Exception:
                continue

    return ""


def _call_apps_script_step(url: str, action: str, timeout: int = 360) -> dict:
    response = requests.get(
        url,
        params={"action": action},
        timeout=timeout,
        allow_redirects=True,
    )
    response.raise_for_status()

    text = (response.text or "").strip()
    if text.startswith("<"):
        return {
            "status": "error",
            "message": (
                "Apps Script mengembalikan halaman HTML (cek pengaturan "
                "'Who has access: Anyone' pada deployment Web App)."
            ),
        }

    try:
        return response.json()
    except ValueError:
        return {"status": "ok", "message": text}


def render_refresh_button(
    apps_script_url: str | None = None,
    label: str = "Refresh Data",
    key: str = "manual_refresh_data_btn",
):
    url = _resolve_apps_script_url(apps_script_url)

    if st.button(label, key=key):
        if not url:
            st.error("`APPS_SCRIPT_URL` kosong atau tidak terbaca di `.streamlit/secrets.toml`.")
            return

        with st.status("Memulai sinkronisasi data dari Apps Script...", expanded=True) as status:
            for action, step_label in SYNC_STEPS:
                st.write(step_label)
                try:
                    result = _call_apps_script_step(url=url, action=action, timeout=360)
                except requests.HTTPError as exc:
                    if action == "copyMaster":
                        st.warning(
                            "Respon HTTP 500 pada `copyMaster` (umum terjadi pada proses ~4 menit). "
                            "Mencoba ulang sekali lagi..."
                        )
                        time.sleep(5)
                        try:
                            result = _call_apps_script_step(
                                url=url, action=action, timeout=360
                            )
                        except requests.RequestException as retry_exc:
                            st.warning(
                                f"`copyMaster` tetap mengembalikan error HTTP saat request ulang: {retry_exc}. "
                                "Melanjutkan ke tahap berikutnya..."
                            )
                            continue
                    else:
                        status.update(
                            label=f"Gagal menghubungi Apps Script pada tahap {action}.",
                            state="error",
                        )
                        st.error(f"Error request pada `{action}`: {exc}")
                        return
                except requests.Timeout:
                    status.update(
                        label=f"Timeout saat menjalankan {action}.",
                        state="error",
                    )
                    st.error(f"Proses `{action}` timeout.")
                    return
                except requests.RequestException as exc:
                    status.update(
                        label=f"Gagal menghubungi Apps Script pada tahap {action}.",
                        state="error",
                    )
                    st.error(f"Error request pada `{action}`: {exc}")
                    return

                step_status = result.get("status")
                if step_status == "busy":
                    status.update(
                        label="Apps Script sedang sibuk.",
                        state="error",
                    )
                    st.warning(result.get("message", "Sedang berjalan."))
                    return

                if step_status == "error":
                    status.update(
                        label=f"Error di Apps Script ({action}).",
                        state="error",
                    )
                    st.error(result.get("message", "Unknown error"))
                    return

                durasi = result.get("durationSeconds")
                if durasi:
                    st.write(f"Selesai `{action}` ({durasi} detik).")

            st.write("Membersihkan cache Streamlit...")
            time.sleep(1.0)
            status.update(
                label="Sinkronisasi selesai! Memuat ulang dashboard...",
                state="complete",
            )

        st.cache_data.clear()
        st.rerun()