import streamlit as st
import pandas as pd
import plotly.express as px

# --- KONFIGURÁCIÓ ---
# A megadott publikus Google Sheet link
SHEET_URL = "https://docs.google.com/spreadsheets/d/1e4VEZL1xvsALoOIq9V2SQuICeQrT5MtWfBm32ad7i8Q/export?format=csv&gid=311133316"

def main():
    st.set_page_config(page_title="Üzleti Adatok Vizualizációja", layout="wide")
    
    st.title("📈 Idősoros Üzleti Mutatók")
    st.info("A grafikon az élő Google Táblázat adatait tükrözi.")

    try:
        # Adatok beolvasása közvetlenül a megadott linkről
        df = pd.read_csv(SHEET_URL)

        # 1. Lépés: Adat előfeldolgozás
        # Biztosítjuk, hogy a 'Dátum' oszlop dátum formátumú legyen
        date_col = 'Dátum'
        if date_col in df.columns:
            df[date_col] = pd.to_datetime(df[date_col])
        else:
            # Ha nincs 'Dátum' nevű oszlop, az elsőt vesszük alapul
            date_col = df.columns[0]
            df[date_col] = pd.to_datetime(df[date_col])

        # 4. Lépés: UI - Legördülő menü összeállítása
        # Csak a numerikus (mennyiségi) oszlopokat kínáljuk fel
        metrics = [col for col in df.columns if col != date_col]
        
        selected_metric = st.selectbox(
            "Válaszd ki a megjeleníteni kívánt mutatót:",
            options=metrics,
            index=0 # Alapértelmezett az első mutató (pl. Bevétel)
        )

        # 5. Lépés: Interaktív vizualizáció készítése
        # Színkódolást is adunk hozzá a látvány kedvéért
        fig = px.line(
            df, 
            x=date_col, 
            y=selected_metric,
            title=f"<b>{selected_metric}</b> alakulása az időben",
            markers=True,
            line_shape="linear",
            render_mode="svg"
        )

        # Grafikon finomhangolása
        fig.update_traces(line_color='#1f77b4', line_width=3, marker=dict(size=8))
        fig.update_layout(
            hovermode="x unified",
            xaxis_title="Idővonal",
            yaxis_title=f"Mennyiség ({selected_metric})",
            template="plotly_white"
        )
        
        # Grafikon megjelenítése
        st.plotly_chart(fig, use_container_width=True)

        # Statisztikai gyorsnézet
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Összesen", f"{df[selected_metric].sum():,.0f}")
        with col2:
            st.metric("Átlag", f"{df[selected_metric].mean():,.2f}")
        with col3:
            st.metric("Maximum", f"{df[selected_metric].max():,.0f}")

    except Exception as e:
        st.error(f"Hiba történt az adatok betöltésekor. Kérlek ellenőrizd a táblázat elérhetőségét!")
        st.exception(e)

if __name__ == "__main__":
    main()
