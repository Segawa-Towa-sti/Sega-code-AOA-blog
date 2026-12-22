# Azure OpenAI 要約サンプル

[ブログ記事](https://tech-lab.sios.jp/archives/55225)で紹介した、Azure OpenAIによる要約処理のサンプルです。

> Azure OpenAIリソースとモデルのデプロイが必要です。実行時には入力文章がAzure OpenAIへ送信され、利用料金が発生する場合があります。機密情報や個人情報を含む文章は入力しないでください。

## ファイル

- `azure_openai_test.py`: Azure OpenAIを呼び出して要約し、処理時間と結果を記録します。
- `豊臣秀長.txt`: サンプル入力です。自分の文章に置き換えて試せます。
- `summary_prompt.txt`: 要約用プロンプトです。
- `requirements-azure.txt`: 必要なPythonパッケージです。

## 実行方法

1. このリポジトリをダウンロードして展開し、展開したフォルダーでターミナルを開きます。
2. Pythonの仮想環境を作成・有効化し、依存パッケージをインストールします。

```bash
python -m venv .venv
```

macOS / Linux:

```bash
source .venv/bin/activate
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

依存パッケージをインストールします。

```bash
python -m pip install -r requirements-azure.txt
```

3. Azure Portalで確認したリソースのEndpointに `/openai/v1/` を付けたURLと、同じリソースのAPIキーを、使用するターミナルに設定します。`AZURE_OPENAI_DEPLOYMENT`には、モデル名ではなくAzure上のデプロイ名を指定してください。

macOS / Linux:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com/openai/v1/"
export AZURE_OPENAI_API_KEY="<your-api-key>"
export AZURE_OPENAI_DEPLOYMENT="<your-deployment-name>"
```

Windows PowerShell:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com/openai/v1/"
$env:AZURE_OPENAI_API_KEY = "<your-api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "<your-deployment-name>"
```

4. サンプル入力を使う場合は、そのまま実行します。

```bash
python azure_openai_test.py
```

要約はターミナルに表示され、結果は `summary_results_azure_compare.csv` に追記されます。

## 別の文章を要約する

`豊臣秀長.txt`の内容を、要約したい文章に置き換えてください。ファイルはUTF-8で保存し、秘密情報や個人情報は含めないでください。

入力ファイル名も変更する場合は、[`azure_openai_test.py`の`INPUT_FILE`設定（11〜16行目、既定のファイル名は14行目）](./azure_openai_test.py#L11-L16)を編集します。コードを変更せずに試す場合は、環境変数 `SUMMARY_INPUT_FILE` に入力ファイルのパスを設定してください。

別の種類の文章を要約する場合は、`summary_prompt.txt`の指示も内容に合わせて変更してください。スクリプトが本文を埋め込むため、プロンプトには `{topic}` を残してください。

**入力ファイルに説明コメントを追加すると、そのコメントも要約対象になります。** 使い方の説明はこのREADMEに記載しています。

## APIキーの取り扱い

APIキーは環境変数で設定し、ソースコードやGitHubに書き込まないでください。キーを誤って公開した場合は、Azure Portalで再生成してください。

## サンプル文章の出典

`豊臣秀長.txt`は、日本語版Wikipediaの[「豊臣秀長」](https://ja.wikipedia.org/wiki/%E8%B1%8A%E8%87%A3%E7%A7%80%E9%95%B7)の記事を出典とするサンプル入力です。記事本文の一部をサンプル用に抜粋しています。本文は[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)に基づいて利用しています。著者情報は[記事の編集履歴](https://ja.wikipedia.org/w/index.php?title=%E8%B1%8A%E8%87%A3%E7%A7%80%E9%95%B7&action=history)を参照してください。
