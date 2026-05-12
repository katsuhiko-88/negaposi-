# 形態素解析をするためのjanomeをimport
from janome.tokenizer import Tokenizer

# pandas
import pandas as pd
'''
データフレームを引数に受け取り、
ネガポジ分析をする関数
'''
# 極性辞書をPythonの辞書にしていく
np_dic = {}
with open("日本語評価極性辞書.trim", "r", encoding="utf-8") as f:
    lines = [line.replace('\n', '').split('\t') for line in f.readlines()]  # 1行1行を読み込み、文字列からリスト化。リストの内包表記の形に
# リストからデータフレームの作成
posi_nega_df = pd.DataFrame(lines, columns = ['word', 'score', 'explain'])
# 念のため前後の空白を除去
posi_nega_df["word"] = posi_nega_df["word"].str.strip()
posi_nega_df["score"] = posi_nega_df["score"].str.strip()    
# データフレームの2つの列から辞書の作成　zip関数を使う
np_dic = dict(zip(posi_nega_df['word'], posi_nega_df['score']))

# 形態素解析をするために必要な記述を書いていく
tokenizer = Tokenizer()

# =========================
# メイン関数
# =========================
def main():
    df = pd.read_csv(r'tweet_data.csv') # CSVファイルを読み込む
    
    negaposi(df)  # ネガポジ分析を実行
# =========================
# ネガポジ分析関数
# =========================
def negaposi(df):

    sentences = df['本文'] # 本文列を取り出す

    # p,n,e,?p?nを数えるための辞書を作成
    result = {'p': 0, 'n': 0, 'e': 0, '?p?n': 0}    

    for sentence in sentences: #ツイートを一つ一つ取り出す
        print("文章:", sentence)

        for token in tokenizer.tokenize(sentence): # 形態素解析をする部分
            word = token.base_form  # ツイートに含まれる単語を抜き出す

            if word in np_dic: # 辞書のキーとして単語があるかどうかの存在確認
                value = np_dic[word] # 値(pかnかeか?p?nのどれか)をvalueという文字で置く
                if value in result: # キーの存在確認
                    result[value] += 1 # p,n,e,?p?nの個数を数える
                        

    summary = result['p'] + result['n'] + result['e'] + result['?p?n'] #全体に対する割合

    emotion_total = result["p"] + result["n"] # 感情語だけの割合

    print(result)


# =========================
# 割合計算
# =========================

    if summary != 0:
        positive_rate = result['p'] / summary
        negative_rate = result['n'] / summary
    else:
        positive_rate = 0
        negative_rate = 0

    if emotion_total != 0:
        emotion_positive_rate = result["p"] / emotion_total
        emotion_negative_rate = result["n"] / emotion_total
    else:
        emotion_positive_rate = 0
        emotion_negative_rate = 0

    print("ポジティブ度:", positive_rate)
    print("ネガティブ度:", negative_rate)
    print("感情ポジティブ率:", emotion_positive_rate)
    print("感情ネガティブ率:", emotion_negative_rate)

# =========================
# CSV保存用のデータフレーム作成
# =========================
    output_df = pd.DataFrame([{
        "ポジティブ語数": result["p"],
        "ネガティブ語数": result["n"],
        "中立語数": result["e"],
        "曖昧語数": result["?p?n"],
        "全体語数": summary,
        "感情語数": emotion_total,
        "ポジティブ度": positive_rate,
        "ネガティブ度": negative_rate,
        "感情ポジティブ率": emotion_positive_rate,
        "感情ネガティブ率": emotion_negative_rate
    }])

# =========================
# CSVに保存
# =========================
    output_df.to_csv(
        "negaposi_result.csv",
        index=False,
        encoding="utf-8-sig"
    )

    print("CSV保存が完了しました：negaposi_result.csv")

# =========================
# 実行ボタン
# =========================
if __name__ == "__main__":
        main()



