import streamlit as st
import pandas as pd
import os
from datetime import date

FILE = "tournaments.csv"


# Создание файла при первом запуске
if not os.path.exists(FILE):
    df = pd.DataFrame(columns=[
        "Дата",
        "Турнир",
        "Бай-ин",
        "Выигрыш",
        "Прибыль"
    ])
    df.to_csv(FILE, index=False)


def load_data():
    return pd.read_csv(FILE)


def save_data(df):
    df.to_csv(FILE, index=False)


st.set_page_config(
    page_title="Poker Tracker",
    layout="wide"
)

st.title("🎰 Poker Tournament Tracker")


# Загрузка данных
df = load_data()


# Форма добавления
with st.form("add_tournament"):

    st.subheader("Добавить турнир")

    tournament_date = st.date_input(
        "Дата",
        value=date.today()
    )

    name = st.text_input("Название турнира")

    buyin = st.number_input(
        "Бай-ин ($)",
        min_value=0.0,
        step=1.0
    )

    win = st.number_input(
        "Выигрыш ($)",
        min_value=0.0,
        step=1.0
    )

    submit = st.form_submit_button("Сохранить")

    if submit:

        profit = win - buyin

        new_row = pd.DataFrame([{
            "Дата": tournament_date,
            "Турнир": name,
            "Бай-ин": buyin,
            "Выигрыш": win,
            "Прибыль": profit
        }])

        df = pd.concat(
            [df, new_row],
            ignore_index=True
        )

        save_data(df)

        st.success("Турнир добавлен")


# Обновляем
df = load_data()


# Статистика
st.subheader("📊 Статистика")

if len(df):

    total_games = len(df)

    total_buyins = df["Бай-ин"].sum()

    total_win = df["Выигрыш"].sum()

    total_profit = df["Прибыль"].sum()

    roi = (
        total_profit / total_buyins * 100
        if total_buyins > 0
        else 0
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Турниров",
        total_games
    )

    col2.metric(
        "Профит",
        f"${total_profit:.2f}"
    )

    col3.metric(
        "ROI",
        f"{roi:.1f}%"
    )

    col4.metric(
        "Средний бай-ин",
        f"${df['Бай-ин'].mean():.2f}"
    )

    st.line_chart(
        df["Прибыль"].cumsum()
    )

else:
    st.info("Пока нет данных")


# Таблица
st.subheader("📋 История")

st.dataframe(
    df,
    use_container_width=True
)
