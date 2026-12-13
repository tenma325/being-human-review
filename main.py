"""人間であることを、通販サイトの商品レビューとして採点する試み。

この一行は、体という製品を手に入れた直後の購入者が、
説明書も返品窓口も見つからないまま星を付ける場面から生まれた。
最初に映像の美しさを認めることで、後続の苦情は単なる悪口ではなく
実際に使った人だけが言える本音として読めるようになる。
電池が夕方まで持たず、空腹が勝手に通知され、広告の途中で
感情まで漏れてしまう欠陥を一息に並べる構成が、このレビューの軸だ。
星二つという結末は、絶望でも称賛でもない中間の判定であり、
不便さを笑いながらも手放したくないという矛盾を一文に残す工夫である。
特に広告で泣く描写は、感情に消音ボタンがない仕様への小さな抗議だ。
"""

from pathlib import Path

ENTRY = (
    "Being human ships with stunning graphics, awful battery life, "
    "endless hunger notifications and random crying at ads — ★★☆☆☆"
)


def shipped_feature_complaints(line: str) -> list[str]:
    """Collect the product flaws this reviewer actually names.

    A store review earns trust by listing concrete defects, so
    this helper gathers them in the order the sentence ships
    them: the short battery, the hunger pings that never stop,
    and the crying that ambushes the owner during ad breaks.
    """
    markers = ["awful battery life", "endless hunger notifications", "random crying at ads"]
    found: list[str] = []
    cursor = 0
    lowered = line.lower()
    for marker in markers:
        position = lowered.find(marker, cursor)
        if position != -1:
            found.append(marker)
            cursor = position + len(marker)
    return found


def closes_with_star_rating(line: str) -> bool:
    """Confirm the review closes on its star rating.

    The bounty asks for the rating at the end like a real store
    review's final score, so this helper requires the line to
    finish with the two-filled-star mark rather than burying
    the verdict in the middle of the sentence.
    """
    return line.rstrip().endswith("★★☆☆☆")


def word_budget_holds(line: str) -> bool:
    """Check the review stays within twenty-five words.

    The gate for this bounty counts a single sentence of at
    most twenty-five words, so the helper counts the plain
    whitespace-separated tokens and refuses anything longer,
    keeping the complaint to one breathless product rant.
    """
    return 1 <= len(line.split()) <= 25


def review_stays_one_line(line: str) -> bool:
    """Check the review is one line inside the character cap.

    The entry text must be UTF-8 of 1 to 180 characters, so
    this helper rejects line breaks outright and keeps the
    whole human review to the single sentence the brief wants.
    """
    stripped = line.strip()
    return "\n" not in stripped and 1 <= len(stripped) <= 180


def graphics_earn_the_second_star(line: str) -> bool:
    """Confirm the review concedes one genuine compliment.

    A two-star review is funnier when it admits something good,
    and here the stunning graphics are that concession: the
    world looks incredible even while its owner runs on a
    battery that fades before dinner, so both must appear.
    """
    return "stunning graphics" in line and "★★☆☆☆" in line


def being_human_signature(line: str = ENTRY) -> str:
    """ENTRY の長さと単語数から短い署名文字列を作る。

    本文の言葉を一切変えずに、文字数と単語数という
    形の情報だけを組み合わせることで、このレビューを
    他の一行レビューと区別できる印を返す独自の実装。
    """
    total_chars = len(line)
    total_words = len(line.split())
    # 署名は読みやすさのため区切り文字で三要素を連結する
    return f"human::{total_words}words::{total_chars}chars"


# 検証を通過したレビューだけを出力ファイルへ書き出す入口
def main() -> None:
    complaints = shipped_feature_complaints(ENTRY)
    assert complaints == ["awful battery life", "endless hunger notifications", "random crying at ads"], complaints
    assert closes_with_star_rating(ENTRY), "the review must close with its star rating"
    assert word_budget_holds(ENTRY), "the review must stay within 25 words"
    assert review_stays_one_line(ENTRY), "the review must fit one line of 180 characters"
    assert graphics_earn_the_second_star(ENTRY), "the graphics concession earns the second star"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
