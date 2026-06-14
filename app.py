import streamlit as st
import pandas as pd
import os

PLAYER_FILE = "players.csv"
RESULT_FILE = "mahjong_results.csv"

# 部員読み込み
if os.path.exists(PLAYER_FILE):
    players = pd.read_csv(PLAYER_FILE)["名前"].tolist()
else:
    players = ["ケニ男", "山田", "鈴木", "田中"]
    pd.DataFrame({"名前": players}).to_csv(
        PLAYER_FILE,
        index=False,
        encoding="utf-8-sig"
    )

# 部員追加
st.title("麻雀部成績管理")

new_player = st.text_input("新しい部員名")

delete_player = st.selectbox(
    "削除する部員",
    players
)

if st.button("部員削除"):

    players.remove(delete_player)

    pd.DataFrame({"名前": players}).to_csv(
        PLAYER_FILE,
        index=False,
        encoding="utf-8-sig"
    )

    st.success(f"{delete_player} を削除しました")

if st.button("部員追加"):

    if new_player != "":

        if new_player not in players:

            players.append(new_player)

            pd.DataFrame({"名前": players}).to_csv(
                PLAYER_FILE,
                index=False,
                encoding="utf-8-sig"
            )

            st.success(f"{new_player} を追加しました")

# 順位入力

game_date = st.date_input("対局日")

rank_options = [""] + players

rank1 = st.selectbox("1位", rank_options)
rank2 = st.selectbox("2位", rank_options)
rank3 = st.selectbox("3位", rank_options)
rank4 = st.selectbox("4位", rank_options)

if "" in [rank1, rank2, rank3, rank4]:
    st.warning("全員選択してください")

elif len({rank1, rank2, rank3, rank4}) != 4:
    st.error("同じ人を複数順位に設定できません")

else:

    if st.button("保存"):

        new_row = pd.DataFrame([{
            "日付": str(game_date),
            "1位": rank1,
            "2位": rank2,
            "3位": rank3,
            "4位": rank4
        }])

        if os.path.exists(RESULT_FILE):

            df = pd.read_csv(RESULT_FILE)
            df = pd.concat([df, new_row], ignore_index=True)

        else:

            df = new_row

        df.to_csv(
            RESULT_FILE,
            index=False,
            encoding="utf-8-sig"
        )

        st.success("保存しました！")

# 成績一覧
if os.path.exists(RESULT_FILE):

    df = pd.read_csv(RESULT_FILE)

    stats = []

    for player in players:

        ranks = []

        for _, row in df.iterrows():

            if row["1位"] == player:
                ranks.append(1)

            elif row["2位"] == player:
                ranks.append(2)

            elif row["3位"] == player:
                ranks.append(3)

            elif row["4位"] == player:
                ranks.append(4)

        if len(ranks) > 0:

            stats.append({
                "名前": player,
                "試合数": len(ranks),
                "1位回数": ranks.count(1),
                "2位回数": ranks.count(2),
                "3位回数": ranks.count(3),
                "4位回数": ranks.count(4),
                "平均順位": round(sum(ranks) / len(ranks), 2)
            })

    stats_df = pd.DataFrame(stats)

    if len(stats_df) > 0:

        stats_df = stats_df.sort_values("平均順位")

        st.subheader("成績一覧")

        st.dataframe(stats_df)

# 試合削除
if os.path.exists(RESULT_FILE):

    st.subheader("試合削除")

    df_delete = pd.read_csv(RESULT_FILE)

    df_delete_display = df_delete.reset_index()

    df_delete_display.columns = [
        "No.",
        "日付",
        "1位",
        "2位",
        "3位",
        "4位"
    ]

    st.dataframe(df_delete_display)

    delete_index = st.selectbox(
        "削除する試合",
        df_delete.index
    )

    if st.button("試合削除"):

        df_delete = df_delete.drop(delete_index)

        df_delete.to_csv(
            RESULT_FILE,
            index=False,
            encoding="utf-8-sig"
        )

        st.success("削除しました")