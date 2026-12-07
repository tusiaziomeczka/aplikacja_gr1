import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Ellipse, Polygon, FancyBboxPatch
from io import BytesIO

# =====================================
# KONFIGURACJA STRONY
# =====================================

st.set_page_config(
    page_title="Kreator Świętego Mikołaja",
    page_icon="🎅",
    layout="wide"
)

st.title("🎅 Kreator Świętego Mikołaja")
st.write(
    "Stwórz własnego Mikołaja! Zmieniaj kolory jego wyglądu "
    "i sprawdź, ile prezentów otrzymasz za swoją grzeczność."
)

# =====================================
# PALETA KOLORÓW
# =====================================

COLORS = {
    "Czerwony": "#d91d3a",
    "Bordowy": "#8b1028",
    "Zielony": "#168447",
    "Niebieski": "#1769aa",
    "Granatowy": "#172f63",
    "Fioletowy": "#8039a8",
    "Złoty": "#d4a52c",
    "Różowy": "#e66b91",
    "Pomarańczowy": "#e87925",
    "Czarny": "#252525",
}

SKIN_COLORS = {
    "Jasna": "#efbd98",
    "Brzoskwiniowa": "#e9ae89",
    "Opalona": "#c9875e",
    "Ciemna": "#875337",
    "Bardzo ciemna": "#593522",
}

HAIR_COLORS = {
    "Białe": "#ffffff",
    "Siwe": "#b9b9b9",
    "Jasny blond": "#e5c27b",
    "Brązowe": "#653b27",
    "Czarne": "#241b19",
    "Rude": "#b95b28",
}

BEARD_COLORS = {
    "Biała": "#ffffff",
    "Siwa": "#b9b9b9",
    "Kremowa": "#f0e2c6",
    "Brązowa": "#653b27",
    "Czarna": "#241b19",
    "Ruda": "#b95b28",
}

GIFT_COLORS = [
    "#d91d3a",
    "#168447",
    "#1769aa",
    "#d4a52c",
    "#8039a8",
    "#e66b91",
]


# =====================================
# PANEL PERSONALIZACJI
# =====================================

st.header("🎨 Personalizacja Mikołaja")

col1, col2 = st.columns(2)

with col1:
    clothing_name = st.selectbox(
        "👘 Kolor ubrania",
        list(COLORS.keys()),
        index=0
    )

    skin_name = st.selectbox(
        "🙂 Kolor skóry",
        list(SKIN_COLORS.keys()),
        index=0
    )

with col2:
    hair_name = st.selectbox(
        "💇 Kolor włosów",
        list(HAIR_COLORS.keys()),
        index=0
    )

    beard_name = st.selectbox(
        "🧔 Kolor brody i wąsów",
        list(BEARD_COLORS.keys()),
        index=0
    )


# =====================================
# GRZECZNOŚĆ UŻYTKOWNIKA
# =====================================

st.divider()
st.header("🎁 Jak bardzo byłeś grzeczny?")

politeness = st.slider(
    "Poziom grzeczności",
    min_value=0,
    max_value=100,
    value=50,
    step=5
)

# Liczba prezentów zależna od grzeczności
gift_count = round(politeness / 10)

if politeness <= 20:
    st.warning("Oj, chyba trzeba poprawić swoje zachowanie! 😉")
elif politeness <= 50:
    st.info("Nieźle! Możesz jeszcze bardziej się postarać.")
elif politeness <= 80:
    st.success("Brawo! Jesteś bardzo grzeczny!")
else:
    st.success("🌟 Wspaniale! Jesteś wyjątkowo grzeczny!")

st.metric(
    label="Liczba prezentów dla Ciebie",
    value=f"{gift_count} 🎁"
)


# =====================================
# FUNKCJE RYSUJĄCE
# =====================================

def ellipse(ax, x, y, w, h, color, z=2, angle=0):
    ax.add_patch(Ellipse(
        (x, y),
        w, h,
        angle=angle,
        facecolor=color,
        edgecolor="none",
        zorder=z
    ))


def circle(ax, x, y, r, color, z=2):
    ax.add_patch(Circle(
        (x, y),
        r,
        facecolor=color,
        edgecolor="none",
        zorder=z
    ))


def poly(ax, points, color, z=2):
    ax.add_patch(Polygon(
        points,
        closed=True,
        facecolor=color,
        edgecolor="none",
        zorder=z
    ))


def rounded(ax, x, y, w, h, color, z=2, r=.15):
    ax.add_patch(FancyBboxPatch(
        (x, y),
        w, h,
        boxstyle=f"round,pad=0,rounding_size={r}",
        facecolor=color,
        edgecolor="none",
        zorder=z
    ))


# =====================================
# FUNKCJA RYSUJĄCA PREZENT
# =====================================

def draw_gift(ax, x, y, color, z=40):

    # Pudełko
    rounded(
        ax, x, y, .65, .48,
        color, z, .04
    )

    # Pionowa wstążka
    rounded(
        ax, x + .27, y, .11, .48,
        "#ffe4a0", z + 1, .02
    )

    # Pozioma wstążka
    rounded(
        ax, x, y + .17, .65, .10,
        "#ffe4a0", z + 1, .02
    )

    # Kokarda
    ellipse(
        ax, x + .25, y + .53,
        .22, .13, "#ffe4a0", z + 2, 25
    )

    ellipse(
        ax, x + .40, y + .53,
        .22, .13, "#ffe4a0", z + 2, -25
    )


# =====================================
# GENEROWANIE MIKOŁAJA
# =====================================

def generate_santa(
    clothing_color,
    skin_color,
    hair_color,
    beard_color,
    gifts
):

    fig, ax = plt.subplots(figsize=(9, 12))

    fig.patch.set_facecolor("#17243b")
    ax.set_facecolor("#17243b")

    ax.set_xlim(0, 10)
    ax.set_ylim(0, 13)
    ax.set_aspect("equal")
    ax.axis("off")

    # TŁO – ŚNIEG

    np.random.seed(25)

    for i in range(100):
        circle(
            ax,
            np.random.uniform(.2, 9.8),
            np.random.uniform(.2, 12.8),
            np.random.uniform(.01, .035),
            "#dcecff",
            1
        )

    # NOGI

    rounded(ax, 3.05, 1.15, 1.35, 2.1, clothing_color, 3, .25)
    rounded(ax, 5.6, 1.15, 1.35, 2.1, clothing_color, 3, .25)

    # BIAŁE OBSZYCIE NOGAWEK

    rounded(ax, 3.0, 1.35, 1.45, .25, "#fff5e8", 4, .09)
    rounded(ax, 5.55, 1.35, 1.45, .25, "#fff5e8", 4, .09)

    # BUTY

    ellipse(ax, 3.65, .85, 1.8, .85, "#211d20", 5)
    ellipse(ax, 6.35, .85, 1.8, .85, "#211d20", 5)

    ellipse(ax, 3.65, .58, 1.65, .16, "#bca477", 6)
    ellipse(ax, 6.35, .58, 1.65, .16, "#bca477", 6)

    # PŁASZCZ

    poly(ax, [
        (2.45, 1.7), (2.7, 4.8), (3.1, 6.1),
        (3.8, 6.65), (6.2, 6.65), (6.9, 6.1),
        (7.3, 4.8), (7.55, 1.7),
        (6.4, 1.55), (5, 1.5), (3.6, 1.55)
    ], clothing_color, 7)

    poly(ax, [
        (3.15, 5.9), (3.7, 6.4), (6.3, 6.4),
        (6.85, 5.9), (6.65, 3.7),
        (6.85, 1.8), (5, 1.7),
        (3.15, 1.8), (3.35, 3.7)
    ], clothing_color, 8)

    # RĘKAWY

    poly(ax, [
        (3.2, 6.1), (2.55, 6.0), (1.9, 5.1),
        (1.65, 4.1), (2.05, 3.65),
        (2.55, 3.85), (3.2, 4.9),
        (3.75, 5.5)
    ], clothing_color, 9)

    poly(ax, [
        (6.8, 6.1), (7.45, 6.0), (8.1, 5.1),
        (8.35, 4.1), (7.95, 3.65),
        (7.45, 3.85), (6.8, 4.9),
        (6.25, 5.5)
    ], clothing_color, 9)

    # MANKIETY

    ellipse(ax, 1.92, 3.85, .85, .48, "#ffffff", 10, -25)
    ellipse(ax, 8.08, 3.85, .85, .48, "#ffffff", 10, 25)

    # RĘKAWICE

    ellipse(ax, 1.7, 3.35, .62, .75, "#922036", 11, -15)
    ellipse(ax, 8.3, 3.35, .62, .75, "#922036", 11, 15)

    # PAS

    rounded(ax, 2.55, 3.1, 4.9, .48, "#30221d", 12, .08)
    rounded(ax, 4.52, 3.04, .96, .6, "#f4c65b", 13, .08)
    rounded(ax, 4.69, 3.16, .62, .36, "#30221d", 14, .04)

    # OBSZYCIE DOŁU PŁASZCZA

    ellipse(ax, 5, 1.65, 5.15, .42, "#ffffff", 15)

    # SZYJA

    rounded(ax, 4.45, 6.2, 1.1, .75, skin_color, 16, .2)

    # GŁOWA

    ellipse(ax, 5, 8.0, 3.05, 3.25, skin_color, 17)

    # WŁOSY PRZY SKRONIACH

    ellipse(ax, 3.72, 8.05, .42, .95, hair_color, 18)
    ellipse(ax, 6.28, 8.05, .42, .95, hair_color, 18)

    # USZY

    ellipse(ax, 3.5, 7.9, .45, .65, skin_color, 19)
    ellipse(ax, 6.5, 7.9, .45, .65, skin_color, 19)

    # POLICZKI

    ellipse(ax, 4.05, 7.7, .6, .36, "#e99d8b", 20)
    ellipse(ax, 5.95, 7.7, .6, .36, "#e99d8b", 20)

    # OCZY

    for x in [4.4, 5.6]:
        ellipse(ax, x, 8.25, .23, .33, "#ffffff", 21)
        circle(ax, x, 8.25, .105, "#38251f", 22)
        circle(ax, x - .03, 8.30, .035, "#ffffff", 23)

    # BRWI – KOLOR WŁOSÓW

    ellipse(ax, 4.4, 8.58, .65, .17, hair_color, 24, 12)
    ellipse(ax, 5.6, 8.58, .65, .17, hair_color, 24, -12)

    # NOS

    ellipse(ax, 5, 7.92, .48, .36, skin_color, 25)

    # BRODA – KOLOR WYBRANY PRZEZ UŻYTKOWNIKA

    ellipse(ax, 5, 6.45, 3.1, 2.15, beard_color, 26)
    ellipse(ax, 5, 6.45, 2.9, 2.0, beard_color, 27)

    ellipse(ax, 4.0, 6.35, .85, 1.15, beard_color, 28)
    ellipse(ax, 6.0, 6.35, .85, 1.15, beard_color, 28)

    ellipse(ax, 4.55, 5.85, .9, .75, beard_color, 28)
    ellipse(ax, 5.45, 5.85, .9, .75, beard_color, 28)
    ellipse(ax, 5, 5.55, .85, .65, beard_color, 28)

    # WĄSY

    ellipse(ax, 4.35, 7.35, 1.3, .52, beard_color, 29, 12)
    ellipse(ax, 5.65, 7.35, 1.3, .52, beard_color, 29, -12)

    # UŚMIECH

    ellipse(ax, 5, 7.02, .45, .07, "#9c5047", 30)

    # CZAPKA

    poly(ax, [
        (3.45, 9.35), (3.5, 10.05), (4.05, 10.75),
        (4.85, 11.2), (5.8, 11.3), (6.55, 10.85),
        (7.05, 10.25), (6.75, 9.4), (5.9, 9.55),
        (5, 9.65), (4.2, 9.55)
    ], clothing_color, 31)

    poly(ax, [
        (3.8, 9.65), (4.2, 10.4), (5.0, 10.9),
        (5.9, 10.95), (6.55, 10.4),
        (6.1, 10.0), (5.0, 10.05), (4.2, 9.9)
    ], clothing_color, 32)

    # FUTRZANY PAS CZAPKI

    ellipse(ax, 5, 9.45, 3.45, .55, "#ffffff", 33)
    ellipse(ax, 5, 9.42, 3.1, .3, "#f5f1ed", 34)

    # POMPON

    circle(ax, 6.85, 10.2, .43, "#ffffff", 35)
    circle(ax, 6.72, 10.32, .13, "#f2f2f2", 36)

    # GWIAZDKI

    ax.scatter(
        [1, 8.8, 1.2, 8.7],
        [10.8, 11.3, 6.1, 7.0],
        marker="*",
        s=150,
        color="#ffe4a0",
        zorder=37
    )

    # =================================
    # PREZENTY
    # =================================

    gift_positions = [
        (.25, .15),
        (1.0, .15),
        (8.0, .15),
        (8.75, .15),
        (.55, .85),
        (1.3, .85),
        (8.0, .85),
        (8.75, .85),
        (.55, 1.55),
        (8.0, 1.55),
    ]

    for i in range(gifts):
        x, y = gift_positions[i]

        draw_gift(
            ax,
            x,
            y,
            GIFT_COLORS[i % len(GIFT_COLORS)]
        )

    # NAPIS Z LICZBĄ PREZENTÓW

    ax.text(
        5,
        12.45,
        f"Twoje prezenty: {gifts}",
        ha="center",
        va="center",
        color="#ffe4a0",
        fontsize=17,
        fontweight="bold"
    )

    plt.tight_layout()

    return fig


# =====================================
# PRZYCISK GENEROWANIA
# =====================================

st.divider()

if st.button(
    "🎅 Stwórz mojego Mikołaja!",
    type="primary",
    use_container_width=True
):

    with st.spinner("Mikołaj przygotowuje prezenty..."):

        fig = generate_santa(
            clothing_color=COLORS[clothing_name],
            skin_color=SKIN_COLORS[skin_name],
            hair_color=HAIR_COLORS[hair_name],
            beard_color=BEARD_COLORS[beard_name],
            gifts=gift_count
        )

        buffer = BytesIO()

        fig.savefig(
            buffer,
            format="png",
            dpi=300,
            bbox_inches="tight",
            facecolor=fig.get_facecolor()
        )

        buffer.seek(0)

        st.session_state["santa_image"] = buffer.getvalue()

        plt.close(fig)

    st.success("🎄 Twój Mikołaj jest gotowy!")


# =====================================
# WYŚWIETLANIE I POBIERANIE
# =====================================

if "santa_image" in st.session_state:

    st.header("✨ Twój wyjątkowy Mikołaj")

    st.image(
        st.session_state["santa_image"],
        caption="Mikołaj stworzony specjalnie dla Ciebie!",
        use_container_width=True
    )

    st.download_button(
        label="⬇️ Pobierz Mikołaja PNG",
        data=st.session_state["santa_image"],
        file_name="moj_mikolaj.png",
        mime="image/png",
        type="primary",
        use_container_width=True
    )

else:

    st.info(
        "Wybierz kolory, ustaw poziom grzeczności "
        "i kliknij przycisk, aby stworzyć Mikołaja."
    )


# =====================================
# STOPKA
# =====================================

st.divider()

st.markdown(
    """
    <div style="text-align:center; color:gray;">
        🎄 Świąteczny Kreator Mikołaja<br>
        Python + Streamlit + Matplotlib
    </div>
    """,
    unsafe_allow_html=True
)
