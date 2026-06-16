import streamlit as st
import pandas as pd
import os
import re
from datetime import date

TOURNAMENTS = "tournaments.csv"
SESSIONS = "sessions.csv"


def init():

    if not os.path.exists(TOURNAMENTS):

        pd.DataFrame(
            columns=[
                "id",
                "date",
                "buyin"
            ]
        ).to_csv(
            TOURNAMENTS,
            index=False
        )

    if not os.path.exists(SESSIONS):

        pd.DataFrame(
            columns=[
                "date",
                "win"
            ]
        ).to_csv(
            SESSIONS,
            index=False)


def load():

    try:

        t = pd.read_csv(
            TOURNAMENTS
        )

    except:

        t = pd.DataFrame(
            columns=[
                "id",
                "date",
                "buyin"
            ]
        )

    try:

        s = pd.read_csv(
            SESSIONS
        )

    except:

        s = pd.DataFrame(
            columns=[
                "date",
                "win"
            ]
        )

    return t, s


def save(t, s):

    t.to_csv(
        TOURNAMENTS,
        index=False
    )

    s.to_csv(
        SESSIONS,
        index=False
    )


init()

tournaments, sessions = load()

st.set_page_config(
    page_title="Poker Tracker",
    layout="wide"
)

st.title("🎰 Трекер турниров")


# ----------------
# ДОБАВИТЬ ТУРНИР
# ----------------

st.header("Добавить турниры")

selected = st.date_input(
    "Дата",
    value=date.today()
)

count = st.number_input(
    "Количество турниров",
    1,
    100,
    1
)

buyin = st.number_input(
    "Бай-ин",
    0.0,
    step=0.5
)

if st.button("Добавить"):

    rows = []

    start = len(tournaments)

    for i in range(count):

        rows.append({

            "id": start+i,

            "date": str(selected),

            "buyin": buyin
        })

    tournaments = pd.concat(
        [
            tournaments,
            pd.DataFrame(rows)
        ]
    )

    save(
        tournaments,
        sessions
    )

    st.success("Добавлено")


# ----------------
# СКРИНШОТ
# ----------------

st.header("Загрузить скрин")

img = st.file_uploader(
    "",
    type=[
        "png",
        "jpg",
        "jpeg"
    ]
)

if img:

    st.info(
        "OCR можно подключить позже через pytesseract"
    )


# ----------------
# ВЫИГРЫШ СЕССИИ
# ----------------

st.header("Результат дня")

profit_date = st.date_input(
    "Дата выигрыша",
    value=selected
)

session_win = st.number_input(
    "Общий выигрыш",
    0.0
)

if st.button("Сохранить результат"):

    sessions = sessions[
        sessions.date != str(
            profit_date
        )
    ]

    sessions.loc[
        len(
            sessions
        )
    ] = [

        str(
            profit_date
        ),

        session_win
    ]

    save(
        tournaments,
        sessions
    )

    st.success("Сессия сохранена")


# ----------------
# СТАТИСТИКА
# ----------------

st.header("Статистика")

days = sorted(
    tournaments.date.unique()
)

cards = []

for d in days:

    daily = tournaments[
        tournaments.date == d
    ]

    buy = daily.buyin.sum()

    row = sessions[
        sessions.date == d
    ]

    win = (
        row.win.values[0]
        if len(row)
        else 0
    )

    profit = win-buy

    roi = (
        profit/buy*100
        if buy
        else 0
    )

    cards.append([

        d,

        len(daily),

        buy,

        win,

        profit,

        roi
    ])


stats = pd.DataFrame(

    cards,

    columns=[

        "Дата",

        "Турниров",

        "Бай-ин",

        "Выигрыш",

        "Профит",

        "ROI"
    ]
)

st.dataframe(
    stats,
    use_container_width=True
)


# ----------------
# УДАЛЕНИЕ
# ----------------

st.header("Удалить турнир")

if len(tournaments):

    delete = st.selectbox(

        "Выбери ID",

        tournaments.id
    )

    if st.button("Удалить"):

        tournaments = tournaments[

            tournaments.id != delete
        ]

        save(
            tournaments,
            sessions
        )

        st.rerun()
