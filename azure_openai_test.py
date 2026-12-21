import csv
import datetime
import os
import time
from pathlib import Path

from openai import OpenAI


DEPLOYMENT_NAME = os.getenv("AZURE_OPENAI_DEPLOYMENT", "gpt-6.1-luna")
INPUT_FILE = Path(
    os.getenv(
        "SUMMARY_INPUT_FILE",
        os.getenv("AZURE_OPENAI_INPUT_FILE", "豊臣秀長.txt"),
    )
)
PROMPT_FILE = Path(os.getenv("SUMMARY_PROMPT_FILE", "summary_prompt.txt"))
CSV_FILE = Path(
    os.getenv("AZURE_OPENAI_RESULTS_CSV", "summary_results_azure_compare.csv")
)


def main() -> None:
    endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
    if not endpoint:
        raise SystemExit(
            "AZURE_OPENAI_ENDPOINT環境変数にエンドポイントを設定してください。"
        )

    api_key = os.getenv("AZURE_OPENAI_API_KEY")
    if not api_key:
        raise SystemExit(
            "AZURE_OPENAI_API_KEY環境変数にAPIキーを設定してください。"
        )

    if not INPUT_FILE.is_file():
        raise SystemExit(f"入力ファイルが見つかりません: {INPUT_FILE}")
    if not PROMPT_FILE.is_file():
        raise SystemExit(f"プロンプトファイルが見つかりません: {PROMPT_FILE}")

    source_text = INPUT_FILE.read_text(encoding="utf-8")
    prompt = PROMPT_FILE.read_text(encoding="utf-8").format(topic=source_text)
    client = OpenAI(base_url=endpoint, api_key=api_key)

    started_at = time.perf_counter()
    response = client.responses.create(
        model=DEPLOYMENT_NAME,
        input=prompt,
        store=False,
    )
    processing_time = time.perf_counter() - started_at
    summary = response.output_text.strip()

    if not summary:
        raise RuntimeError("モデルからテキスト応答が返りませんでした。")

    print(summary)
    print(f"モデル: {DEPLOYMENT_NAME}")
    print(f"処理時間: {processing_time:.2f}秒")

    fieldnames = [
        "日時",
        "モデル",
        "入力ファイル",
        "入力文字数",
        "処理時間",
        "要約結果",
    ]
    with CSV_FILE.open("a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        if file.tell() == 0:
            writer.writeheader()
        writer.writerow(
            {
                "日時": datetime.datetime.now().astimezone().isoformat(
                    timespec="seconds"
                ),
                "モデル": DEPLOYMENT_NAME,
                "入力ファイル": INPUT_FILE.name,
                "入力文字数": len(source_text),
                "処理時間": round(processing_time, 2),
                "要約結果": summary.replace("\n", " "),
            }
        )


if __name__ == "__main__":
    main()