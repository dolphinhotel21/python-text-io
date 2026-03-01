import time
import os
import re

# 一文字ずつ表示する関数
def type_out(text, delay=0.3):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()  # 最後に改行

# 画面をクリアする関数
def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

# ユーザー入力（苗字と名前）
clear_screen()
a = input("苗字を入力してください：\n")
clear_screen()
b = input("名前を入力してください：\n")
clear_screen()

# 出力（名前を一文字ずつ表示）
type_out(f"こんにちは、{a} {b}さん")

# 1秒待機
time.sleep(1)

# 次の会話
type_out(f"{a}さん、今日は良い天気ですね! 体調はどうですか？")
c = input("体調を入力してください：\n")
clear_screen()

# ポジティブ・ネガティブ・中立のキーワードリスト
positive_keywords = ["良い", "元気", "好調", "最高", "快調", "素晴らしい", "絶好調"]
negative_keywords = ["悪い", "疲れた", "しんどい", "だるい", "調子が悪い", "最悪", "病気"]
neutral_keywords = ["普通", "まあまあ", "微妙", "そこそこ", "ぼちぼち"]

# 正規表現でキーワードを判定
if any(re.search(keyword, c) for keyword in positive_keywords):
    type_out("それは良かったです！引き続き素晴らしい一日をお過ごしください。")
elif any(re.search(keyword, c) for keyword in negative_keywords):
    type_out("大変ですね…。無理せずゆっくり休んでくださいね。")
elif any(re.search(keyword, c) for keyword in neutral_keywords):
    type_out("そうですか。ゆったりした一日をお過ごしくださいね。")
else:
    type_out("そうですか。無理せずお過ごしくださいね！")
